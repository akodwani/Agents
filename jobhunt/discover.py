"""Employer discovery: careers-page resolution and ATS detection.

Given an employer name and (optionally) a website, work out where its jobs
actually live. Order of attempts:

 1. any known/declared careers URL
 2. common careers paths on the employer domain
 3. ATS links found on those pages
 4. sitemap.xml scan for job-shaped URLs
"""

from __future__ import annotations

import re
from urllib.parse import urljoin, urlparse

from .ats import detect_ats, ADAPTERS
from .extract import links, html_to_text
from .fetch import Fetcher

CAREERS_PATHS = [
    "/careers", "/careers/", "/jobs", "/jobs/", "/about/careers", "/company/careers",
    "/join-us", "/work-with-us", "/opportunities", "/careers/open-positions",
    "/about/jobs", "/employment", "/careers/jobs", "/team/careers", "/careers/openings",
]

CAREERS_LINK_RE = re.compile(r"\b(careers?|jobs|join[- ]us|work with us|open (?:roles|positions)|employment|opportunities)\b", re.I)

ATS_HOST_RE = re.compile(
    r"(greenhouse\.io|lever\.co|ashbyhq\.com|workable\.com|smartrecruiters\.com|"
    r"jobvite\.com|icims\.com|bamboohr\.com|applytojob\.com|teamtailor\.com|"
    r"recruitee\.com|breezy\.hr|comeet\.com|rippling\.com|myworkdayjobs\.com|"
    r"pinpointhq\.com|jobs\.gem\.com|paylocity\.com|adp\.com|ultipro\.com|"
    r"successfactors\.com|taleo\.net|jazz\.co)", re.I)


def normalise_site(website: str) -> str:
    if not website:
        return ""
    if not website.startswith("http"):
        website = "https://" + website
    p = urlparse(website)
    return f"{p.scheme}://{p.netloc}"


def find_careers_url(website: str, f: Fetcher) -> tuple[str | None, str]:
    """Return (careers_url, status). Status is ok | unresolved | blocked | error."""
    base = normalise_site(website)
    if not base:
        return None, "unresolved"

    home = f.get(base)
    if home.blocked:
        return None, "blocked"
    if home.ok:
        for href in links(home.text, home.url):
            if urlparse(href).netloc and ATS_HOST_RE.search(href):
                return href, "ok"
        for href in links(home.text, home.url):
            path = urlparse(href).path.lower()
            if CAREERS_LINK_RE.search(path) and urlparse(href).netloc.endswith(urlparse(base).netloc.split(":")[0][-20:]):
                return href, "ok"

    for path in CAREERS_PATHS[:8]:
        r = f.get(urljoin(base, path))
        if r.ok and len(r.text) > 1500:
            return r.final_url or r.url, "ok"
        if r.blocked:
            return None, "blocked"
    return None, "unresolved"


def resolve_ats(careers_url: str, f: Fetcher) -> tuple[str | None, str | None, str | None]:
    """Return (provider, slug, board_url) for a careers page."""
    provider, slug = detect_ats(careers_url or "")
    if provider:
        from .ats import BY_NAME
        return provider, slug, BY_NAME[provider].board_url(slug)

    r = f.get(careers_url)
    if not r.ok:
        return None, None, None

    # Direct ATS links, iframes and embed scripts all show up in the raw HTML.
    for href in links(r.text, r.url):
        provider, slug = detect_ats(href)
        if provider:
            from .ats import BY_NAME
            return provider, slug, BY_NAME[provider].board_url(slug)
    for m in ATS_HOST_RE.finditer(r.text):
        window = r.text[max(0, m.start() - 200): m.end() + 200]
        for cand in re.findall(r"https?://[^\s\"'<>]+", window):
            provider, slug = detect_ats(cand)
            if provider:
                from .ats import BY_NAME
                return provider, slug, BY_NAME[provider].board_url(slug)
    return None, None, None


JOB_URL_RE = re.compile(r"/(?:job|jobs|career|careers|position|posting|opening|vacanc|view)[s]?/[^/]+", re.I)

_ROLE_WORD = re.compile(r"\b(assistant|associate|coordinator|specialist|manager|producer|intern|editor|writer|"
                        r"analyst|receptionist|director|designer|planner|stylist|agent|representative|lead)\b", re.I)


def fill_detail(stub: dict, f: Fetcher) -> dict | None:
    """Open a company-site posting and read what a board API would have given:
    title, location, text (and salary/dates where the page has JobPosting data)."""
    from .extract import job_posting_ld, parse_job_posting_ld
    r = f.get(stub["url"])
    if not r.ok:
        return None
    ld = job_posting_ld(r.text)
    if ld:
        d = parse_job_posting_ld(ld)
        out = {**stub, **{k: v for k, v in d.items() if v}}
    else:
        text = html_to_text(r.text, limit=12000)
        heads = [html_to_text(h, limit=200).strip() for h in re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", r.text, re.I | re.S)]
        title = next((h for h in heads if _ROLE_WORD.search(h) and len(h) < 90), "")
        if not title:
            m = re.search(r"<title[^>]*>(.*?)</title>", r.text, re.I | re.S)
            title = re.split(r"\s[|\-–]\s", html_to_text(m.group(1), limit=200))[0].strip() if m else ""
        out = {**stub, "title": title, "description": text}
    out["needs_detail"] = False
    out["description"] = out.get("description") or html_to_text(r.text, limit=12000)
    text = out["description"]
    # A title without a role word ("Working with us") is the page, not the job:
    # look for the role named in the text ("...a full-time Casting & Media Assistant").
    if not _ROLE_WORD.search(out.get("title") or ""):
        m = re.search(r"((?:[A-Z][\w+/.-]*\s+(?:&\s+)?){1,4}(?:Assistant|Associate|Coordinator|Specialist|Manager|"
                      r"Producer|Intern|Editor|Writer|Analyst|Receptionist|Designer|Planner|Stylist|Agent|Representative))\b", text)
        if m:
            out["title"] = m.group(1).strip()
    # Location: an explicit "Location:" line, else a city-state at the end of the URL.
    if not out.get("location"):
        m = re.search(r"\bLocation\s*:\s*([^|\n$]{2,60}?)(?:\s{2,}|\||\$|\n|$)", text)
        if m:
            out["location"] = m.group(1).strip(" ,.-")
        else:
            m = re.search(r"-([A-Z][a-z]+(?:-[A-Z][a-z]+)*)-([A-Z]{2})/?$", out["url"])
            if m:
                out["location"] = f"{m.group(1).replace('-', ' ')}, {m.group(2)}"
            elif re.search(r"-Remote(?:-|/|$)", out["url"]):
                out["location"] = "Remote"
    out["title"] = re.sub(r"\s+", " ", out.get("title") or "").strip()
    # "Production Coordinator at ALICE + OLIVIA": drop the employer suffix.
    m = re.search(r"\s+at\s+(.{2,60})$", out["title"])
    if m and _norm(m.group(1)) and _norm(m.group(1)) == _norm(out.get("company") or ""):
        out["title"] = out["title"][:m.start()].strip()
    # Still no location: the first "City, ST" or "City, United States" in the
    # page header ("Production Coordinator New York , United States").
    if not out.get("location"):
        m = re.search(r"\b((?:[A-Z][a-z]+ ){0,2}[A-Z][a-z]+)\s*,\s*(United States|USA|[A-Z]{2})\b", text[:4000])
        if m:
            out["location"] = f"{m.group(1)}, {m.group(2)}"
    return out if out["title"] else None


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def sitemap_job_urls(website: str, f: Fetcher, limit: int = 400) -> list[str]:
    base = normalise_site(website)
    if not base:
        return []
    found: list[str] = []
    queue = [urljoin(base, "/sitemap.xml"), urljoin(base, "/sitemap_index.xml")]
    seen = set()
    while queue and len(found) < limit:
        sm = queue.pop(0)
        if sm in seen:
            continue
        seen.add(sm)
        r = f.get(sm)
        if not r.ok:
            continue
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", r.text)
        for loc in locs:
            if loc.endswith(".xml") and len(seen) < 12:
                queue.append(loc)
            elif JOB_URL_RE.search(urlparse(loc).path):
                found.append(loc)
    return found[:limit]


def scrape_careers_page(careers_url: str, f: Fetcher) -> list[dict]:
    """Last-resort extraction of job links from a company-hosted careers page."""
    r = f.get(careers_url)
    if not r.ok:
        return []
    out, seen = [], set()
    # An employer's page on an industry job board (EntertainmentCareers.net
    # "c-<company>-jobs"): only that company's postings count, never the
    # board's featured jobs from other companies shown beside them.
    own = re.search(r"entertainmentcareers\.net/c-([^/?#]+?)-jobs", r.url, re.I)
    own_key = re.sub(r"[^a-z0-9]", "", own.group(1).lower()) if own else ""
    if own and re.search(r"Showing 0\S*0 of 0", r.text):
        return []
    for href in links(r.text, r.url):
        p = urlparse(href)
        if not JOB_URL_RE.search(p.path):
            continue
        seg = re.sub(r"[^a-z0-9]", "", p.path.lstrip("/").split("/")[0].lower())
        # "goldcrest-post" postings on the "goldcrest-post-productions-ltd" page: either may be the longer name.
        if own and not (seg.startswith(own_key) or own_key.startswith(seg)) or (own and len(seg) < 4):
            continue
        if href in seen or p.path.rstrip("/") in {"/jobs", "/careers"}:
            continue
        seen.add(href)
        out.append({"url": href, "application_url": href, "title": "",
                    "location": "", "ats_provider": "company_site", "needs_detail": True})
    if not out:
        # A careers page with no posting links may be the posting itself.
        out.append({"url": r.url, "application_url": r.url, "title": "", "location": "",
                    "ats_provider": "company_site", "needs_detail": True})
    return out[:200]
