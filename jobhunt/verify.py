"""Live-job verification.

A search result is not evidence that a job is open. Every admitted posting is
re-opened at its canonical URL and classified:

    LIVE_CONFIRMED  page loads, title+employer present, apply mechanism found,
                    no closure language, validThrough (if any) not past
    LIKELY_LIVE     page loads and looks like the posting, but one signal is
                    missing (no apply control found, or JS-only page)
    UNCERTAIN       could not be fetched (blocked host, network error)
    DEAD            404 / closure language / validThrough in the past
"""

from __future__ import annotations

import datetime as dt
import pathlib
import re
from urllib.parse import urlparse

from .config.taxonomy import CLOSED_PATTERNS
from .db import now
from .extract import html_to_text, run_ended, job_posting_ld, parse_job_posting_ld
from .fetch import Fetcher
from .normalize import norm_company, norm_title

APPLY_RE = re.compile(
    r"(apply now|apply for this job|submit (?:your )?application|apply online|"
    r"start your application|<form[^>]+apply|id=[\"']apply|class=[\"'][^\"']*apply|"
    r"application form|apply to this job|/apply\b|"
    # Small employers often take applications by email: "To apply, send a resume to ..."
    r"to apply[^.]{0,120}(?:e-?mail|send|submit)|(?:e-?mail|send) (?:your |a )?(?:resume|cv)\b)", re.I)

CLOSED_RE = re.compile("|".join(CLOSED_PATTERNS), re.I)

_CHROMIUM = "/opt/pw-browsers/chromium"


def _title_present(title: str, text: str) -> bool:
    if not title:
        return False
    t = norm_title(title)
    words = [w for w in t.split() if len(w) > 3]
    if not words:
        return title.lower() in text.lower()
    hay = norm_title(text[:20000])
    hits = sum(1 for w in words if w in hay)
    return hits >= max(1, int(len(words) * 0.6))


# ------------------------------------------------------------ ATS APIs --
# A posting page can keep rendering after the job closes (SmartRecruiters), or
# redirect to the board root (Greenhouse), so the page alone is weak evidence.
# Each ATS also exposes the posting through its public board API, which drops
# a job the moment it closes. That answer is decisive either way.

_GH = re.compile(r"(?:job-boards|boards)\.greenhouse\.io/([^/?#]+)/jobs/(\d+)")
_GH_JID = re.compile(r"[?&]gh_jid=(\d+)")
_BAMBOO = re.compile(r"([a-z0-9_-]+)\.bamboohr\.com/careers/(\d+)", re.I)
_LEVER = re.compile(r"jobs\.lever\.co/([^/?#]+)/([0-9a-f-]{36})")
_ASHBY = re.compile(r"jobs\.ashbyhq\.com/([^/?#]+)/([0-9a-f-]{36})")
_SR = re.compile(r"jobs\.smartrecruiters\.com/([^/?#]+)/(\d+)")
_WORKABLE = re.compile(r"apply\.workable\.com/([^/?#]+)/j/([0-9A-Za-z]+)")
_WORKDAY = re.compile(r"https://([a-z0-9-]+)\.(wd\d+)\.myworkdayjobs\.com/(?:[a-z]{2}-[A-Z]{2}/)?([^/?#]+)/job/([^?#]+)")


def _json(r):
    import json
    try:
        return json.loads(r.text)
    except Exception:
        return None


def ats_api_status(url: str, f: Fetcher, gh_board: str = "") -> tuple[str | None, str]:
    """Ask the posting's own ATS whether it is still open.

    Returns ("open" | "closed" | None, evidence). None means the ATS could not
    say (unsupported provider, network refusal, unexpected response).
    `gh_board` is the employer's Greenhouse board, for links that open on the
    company's own site and carry only the posting id (?gh_jid=...)."""
    u = url or ""
    m, jid = _GH.search(u), _GH_JID.search(u)
    board, posting = (m[1], m[2]) if m else (gh_board, jid[1]) if gh_board and jid else ("", "")
    if board:
        r = f.get(f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs/{posting}", retries=1)
        if r.status == 404:
            return "closed", "Greenhouse board API: posting no longer on the board (404)"
        if r.ok and (_json(r) or {}).get("id"):
            return "open", "Greenhouse board API lists the posting"
        return None, ""
    m = _BAMBOO.search(u)
    if m:
        r = f.get(f"https://{m[1]}.bamboohr.com/careers/{m[2]}/detail", retries=1)
        if r.status == 404:
            return "closed", "BambooHR board: posting not found (404)"
        state = (((_json(r) or {}).get("result") or {}).get("jobOpening") or {}).get("jobOpeningStatus") if r.ok else None
        if state:
            return ("open", "BambooHR board marks the posting Open") if state == "Open" else (
                "closed", f"BambooHR board marks the posting {state}")
        return None, ""
    m = _LEVER.search(u)
    if m:
        r = f.get(f"https://api.lever.co/v0/postings/{m[1]}/{m[2]}", retries=1)
        if r.status == 404:
            return "closed", "Lever postings API: posting not found (404)"
        if r.ok and (_json(r) or {}).get("id"):
            return "open", "Lever postings API lists the posting"
        return None, ""
    m = _SR.search(u)
    if m:
        r = f.get(f"https://api.smartrecruiters.com/v1/companies/{m[1]}/postings/{m[2]}", retries=1)
        if r.status == 404:
            return "closed", "SmartRecruiters API: posting not found (404)"
        d = _json(r) if r.ok else None
        if d and d.get("id"):
            if d.get("active") is False:
                return "closed", "SmartRecruiters API: posting marked inactive"
            return "open", "SmartRecruiters API lists the posting"
        return None, ""
    m = _ASHBY.search(u)
    if m:
        r = f.get(f"https://api.ashbyhq.com/posting-api/job-board/{m[1]}", retries=1)
        d = _json(r) if r.ok else None
        if d and isinstance(d.get("jobs"), list):
            ids = {str(j.get("id")) for j in d["jobs"]}
            if m[2] in ids:
                return "open", "Ashby job-board API lists the posting"
            return "closed", "Ashby job-board API: posting no longer on the board"
        return None, ""
    m = _WORKABLE.search(u)
    if m:
        r = f.get(f"https://apply.workable.com/api/v1/widget/accounts/{m[1]}", retries=1)
        d = _json(r) if r.ok else None
        if d and isinstance(d.get("jobs"), list):
            codes = {str(j.get("shortcode", "")).upper() for j in d["jobs"]}
            if m[2].upper() in codes:
                return "open", "Workable widget API lists the posting"
            return "closed", "Workable widget API: posting no longer on the board"
        return None, ""
    m = _WORKDAY.search(u)
    if m:
        tenant, wd, site, path = m[1], m[2], m[3], m[4]
        r = f.get(f"https://{tenant}.{wd}.myworkdayjobs.com/wday/cxs/{tenant}/{site}/job/{path}", retries=1)
        if r.status in (404, 410):
            return "closed", f"Workday CXS API: posting not found ({r.status})"
        d = _json(r) if r.ok else None
        info = (d or {}).get("jobPostingInfo") if d else None
        if info:
            if info.get("canApply") is False:
                return "closed", "Workday CXS API: posting no longer accepts applications"
            return "open", "Workday CXS API lists the posting"
        return None, ""
    return None, ""


def verify(url: str, expected_title: str, expected_company: str, f: Fetcher,
           use_browser: bool = True, gh_board: str = "") -> dict:
    """Verify one posting URL. Returns dict of verification fields."""
    out = {
        "verification_status": "UNCERTAIN",
        "verification_timestamp": now(),
        "verification_evidence": "",
        "final_url": url,
    }
    if not url or not url.startswith("http"):
        out["verification_status"] = "UNCERTAIN"
        out["verification_evidence"] = "no usable URL"
        return out

    api_state, api_ev = ats_api_status(url, f, gh_board)
    if api_state == "closed":
        out["verification_status"] = "DEAD"
        out["verification_evidence"] = api_ev
        return out

    r = f.get(url)
    evidence: list[str] = [api_ev] if api_ev else []

    # Greenhouse sends a closed posting back to the board root with ?error=true.
    if r.ok and r.final_url and "error=true" in r.final_url and "greenhouse" in r.final_url:
        out["verification_status"] = "DEAD"
        out["verification_evidence"] = "Greenhouse redirected to board root (?error=true): posting closed"
        return out

    if r.status == 404 or (r.status and r.status >= 400 and r.status not in (401, 403, 429)):
        out["verification_status"] = "DEAD"
        out["verification_evidence"] = f"HTTP {r.status}"
        return out
    if not r.ok and api_state == "open":
        out["verification_status"] = "LIKELY_LIVE"
        out["verification_evidence"] = api_ev + "; posting page itself could not be loaded"
        return out
    if not r.ok:
        reason = (r.reason or f"HTTP {r.status}")
        if "ProxyError" in reason or "403 Forbidden" in reason:
            reason = "host unreachable from this machine (egress proxy refused the connection)"
        out["verification_evidence"] = reason[:160]
        out["verification_status"] = "UNCERTAIN"
        return out

    html = r.text
    out["final_url"] = r.final_url or url
    text = html_to_text(html, limit=60000)

    # Check closure on the server-rendered page *before* any browser render:
    # some boards print "this job has expired" statically and then hydrate a
    # generic shell that no longer says so.
    m = CLOSED_RE.search(text[:8000])
    if m:
        out["verification_status"] = "DEAD"
        out["verification_evidence"] = f"closure language: '{m.group(0)[:60]}'"
        return out

    if len(text) < 400 and use_browser:
        rendered = render_with_browser(url)
        if rendered:
            html = rendered
            text = html_to_text(html, limit=60000)
            evidence.append("rendered with headless browser")

    if CLOSED_RE.search(text[:8000]):
        m = CLOSED_RE.search(text[:8000])
        out["verification_status"] = "DEAD"
        out["verification_evidence"] = f"closure language: '{m.group(0)[:60]}'"
        return out

    ld = job_posting_ld(html)
    if ld:
        parsed = parse_job_posting_ld(ld)
        evidence.append("JobPosting JSON-LD present")
        out["ld"] = parsed
        vt = parsed.get("valid_through")
        if vt:
            try:
                if dt.date.fromisoformat(vt[:10]) < dt.date.today():
                    out["verification_status"] = "DEAD"
                    out["verification_evidence"] = f"validThrough {vt} is in the past"
                    return out
                evidence.append(f"validThrough {vt} still in future")
            except ValueError:
                pass
        if parsed.get("date_posted"):
            evidence.append(f"datePosted {parsed['date_posted']}")

    title_ok = _title_present(expected_title, text) or (
        ld is not None and _title_present(expected_title, (out.get("ld") or {}).get("title", "")))
    company_ok = (not expected_company) or norm_company(expected_company).split()[0] in \
        norm_company(text[:20000] + " " + ((out.get("ld") or {}).get("company", "")))
    apply_ok = bool(APPLY_RE.search(html))

    if title_ok:
        evidence.append("title present on page")
    if company_ok:
        evidence.append("employer present on page")
    if apply_ok:
        evidence.append("apply mechanism found")

    if urlparse(url).path.lower().endswith(".pdf"):
        # A PDF can stay online after the job is filled: never confirmed from the file alone.
        ended = run_ended(url, html_to_text(r.text, limit=20000))
        if ended:
            out["verification_status"] = "DEAD"
            evidence.append(f"posted as a PDF whose work dates ended {ended}")
        else:
            out["verification_status"] = "LIKELY_LIVE" if title_ok else "UNCERTAIN"
            evidence.append("posted as a PDF, still online; ask the employer whether it is open")
    elif api_state == "open" and (title_ok or company_ok or ld):
        # The employer's own ATS lists it as open and the posting page loaded:
        # that is the apply mechanism, whether or not the button is server-rendered.
        out["verification_status"] = "LIVE_CONFIRMED"
    elif title_ok and apply_ok and (company_ok or ld):
        out["verification_status"] = "LIVE_CONFIRMED"
    elif title_ok or ld or api_state == "open":
        out["verification_status"] = "LIKELY_LIVE"
    else:
        out["verification_status"] = "UNCERTAIN"
        evidence.append("page loaded but posting content not recognised")

    out["verification_evidence"] = "; ".join(evidence)
    return out


_BROWSER_OK: bool | None = None


def render_with_browser(url: str, timeout_ms: int = 25000) -> str | None:
    """Render a JS-heavy posting (Workday, iCIMS, some SPAs) with Playwright."""
    global _BROWSER_OK
    if _BROWSER_OK is False:
        return None
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        _BROWSER_OK = False
        return None
    try:
        with sync_playwright() as p:
            # This machine ships Chromium at a fixed path that does not match
            # Playwright's own browser registry, so point at it when present.
            opts: dict = {"headless": True, "args": ["--no-sandbox"]}
            if pathlib.Path(_CHROMIUM).exists():
                opts["executable_path"] = _CHROMIUM
            browser = p.chromium.launch(**opts)
            page = browser.new_page(user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                                              "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36")
            page.goto(url, timeout=timeout_ms, wait_until="domcontentloaded")
            page.wait_for_timeout(2500)
            html = page.content()
            browser.close()
            _BROWSER_OK = True
            return html
    except Exception:
        return None
