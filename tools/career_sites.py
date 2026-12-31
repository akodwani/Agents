"""Find and track company careers websites, so each run reaches new employers' own sites.

Employers whose jobs are on no public job board (Greenhouse, Lever, ...) are read
from their own careers page instead. This environment can only reach a website
once the person running it approves that site, so each run:

  1. plan     list employers whose careers site has not been looked up yet, as
              web searches for Claude to run ("<employer> careers jobs");
  2. add      record what the searches found: a job-board link becomes that
              employer's board at once; any other careers page is stored and its
              site queued as needing access; "none found" is recorded too;
  3. pending  print the queued sites, to request access for in one batch;
  4. check    after approval, read each site's robots.txt: readable sites are
              crawled from then on; a CAPTCHA or anti-bot wall, or a robots.txt
              that forbids the careers page, is recorded and never retried.

Usage:
  python tools/career_sites.py plan [-n 80]
  python tools/career_sites.py add found.json     # [{"employer": ..., "url": ... | null, "note": ...}]
  python tools/career_sites.py pending [--mark-requested]
  python tools/career_sites.py check
  python tools/career_sites.py status
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jobhunt.ats import BY_NAME, detect_ats     # noqa: E402
from jobhunt.db import connect, now             # noqa: E402
from jobhunt.fetch import Fetcher               # noqa: E402


# Boards whose hosts this environment already allows for every employer.
OPEN_PROVIDERS = {"greenhouse", "lever", "ashby", "workable", "recruitee", "smartrecruiters"}


def plan(conn, n: int) -> list[dict]:
    rows = conn.execute(
        "SELECT name, MAX(priority) p, MAX(rowid) r FROM employers WHERE COALESCE(ats_provider,'') IN ('', 'company_site') "
        "AND COALESCE(careers_url,'') = '' AND careers_lookup_at IS NULL "
        "GROUP BY LOWER(TRIM(name)) ORDER BY p DESC, r DESC LIMIT ?", (n,)).fetchall()
    return [{"employer": r["name"], "query": f"{r['name']} careers jobs"} for r in rows]


def probe(host: str, url: str, f: Fetcher) -> tuple[str, str]:
    """Can this machine read the site, under its own rules?"""
    # A redirect to a host that needs its own approval ("papercup.com" -> "www.papercup.com").
    import requests
    try:
        f.session.get(f"https://{host}/robots.txt", timeout=20)
    except requests.exceptions.ProxyError as exc:
        other = _redirect_host(str(exc), host)
        if other:
            return "needs_access", f"redirects to host='{other}'"
    except requests.RequestException:
        pass
    r = f.get(f"https://{host}/robots.txt", retries=0)
    if r.reason.startswith("network: ProxyError") or "refused by network policy" in r.reason:
        other = _redirect_host(r.reason, host)
        return "needs_access", (f"redirects to host='{other}'" if other else
                                "this environment does not allow the site yet")
    if "anti-bot" in r.reason or r.status in (403, 429):
        return "blocked_captcha", r.reason or f"HTTP {r.status}"
    if not f.allowed(url):
        return "robots_disallowed", "robots.txt forbids the careers page"
    page = f.get(url, retries=0)
    if "anti-bot" in page.reason or page.status in (401, 403, 429):
        return "blocked_captcha", page.reason or f"HTTP {page.status}"
    if not page.ok:
        return "unreachable", page.reason or f"HTTP {page.status}"
    return "readable", "robots.txt allows it and the page loads"


def _redirect_host(note: str, host: str) -> str | None:
    """A refusal naming another host means the site redirects there: that host needs access too."""
    m = re.search(r"host='([^']+)'", note or "")
    return m.group(1).lower() if m and m.group(1).lower() != host else None


def _queue_redirect(conn, row_host: str, employer: str, url: str, note: str) -> None:
    other = _redirect_host(note, row_host)
    if not other:
        return
    conn.execute("INSERT OR IGNORE INTO career_sites (host, employer, url, status, found_at, note) VALUES (?,?,?,?,?,?)",
                 (other, employer, url, "needs_access", now(), f"{row_host} redirects here"))
    conn.execute("UPDATE career_sites SET status='needs_access', note=? WHERE host=?",
                 (f"redirects to {other}, which needs access", row_host))


def _probe_all(urls: list[str], f: Fetcher, workers: int = 8) -> dict[str, tuple[str, str]]:
    """Test the new sites several at once. Only one address per site is tested
    here, so every site still sees one slow visitor; the rest wait their turn."""
    from concurrent.futures import ThreadPoolExecutor
    per_host: dict[str, str] = {}
    for u in urls:
        provider, slug = detect_ats(u) if u else (None, None)
        if provider in BY_NAME and slug:
            if provider in OPEN_PROVIDERS:
                continue
            u = BY_NAME[provider].board_url(slug)
        if u:
            per_host.setdefault(urlparse(u).netloc.lower(), u)
    # Each worker gets its own fetcher when it is the real one; tests pass a stand-in.
    make = (lambda: Fetcher(default_retries=0)) if type(f) is Fetcher else (lambda: f)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {u: pool.submit(probe, h, u, make()) for h, u in per_host.items()}
        return {u: j.result() for u, j in jobs.items()}


def add(conn, items: list[dict], f: Fetcher) -> dict:
    counts = {"board": 0, "site": 0, "none": 0, "unknown_employer": 0}
    probed = _probe_all([(it.get("url") or "").strip() for it in items], f)
    for it in items:
        emps = conn.execute("SELECT * FROM employers WHERE LOWER(TRIM(name))=LOWER(TRIM(?))",
                            (it["employer"],)).fetchall()
        if not emps:
            counts["unknown_employer"] += 1
            continue
        # The same employer listed twice under one name: record the lookup on both.
        for other in emps[1:]:
            conn.execute("UPDATE employers SET careers_lookup_at=? WHERE employer_id=?", (now(), other["employer_id"]))
        emp = emps[0]
        url = (it.get("url") or "").strip()
        conn.execute("UPDATE employers SET careers_lookup_at=? WHERE employer_id=?", (now(), emp["employer_id"]))
        if not url:
            note = it.get("note") or "no careers site found by search"
            conn.execute("UPDATE employers SET notes=TRIM(COALESCE(notes,'') || ' ' || ?) WHERE employer_id=?",
                         (f"[careers lookup {now()[:10]}: {note}]", emp["employer_id"]))
            counts["none"] += 1
            continue
        provider, slug = detect_ats(url)
        if provider in BY_NAME and slug:
            board = BY_NAME[provider].board_url(slug)
            conn.execute("UPDATE employers SET ats_provider=?, ats_slug=?, ats_url=?, last_checked=NULL "
                         "WHERE employer_id=?", (provider, slug, board, emp["employer_id"]))
            counts["board"] += 1
            if provider in OPEN_PROVIDERS:
                continue
            # A board on its own subdomain (JazzHR, Workday tenants): its host needs access too.
            url = board
        else:
            conn.execute("UPDATE employers SET careers_url=?, ats_provider='', ats_slug='', last_checked=NULL "
                         "WHERE employer_id=?", (url, emp["employer_id"]))
            counts["site"] += 1
        host = urlparse(url).netloc.lower()
        status, note = probed.get(url) or probe(host, url, f)
        known = conn.execute("SELECT employer FROM career_sites WHERE host=?", (host,)).fetchone()
        employers = ", ".join(sorted({*(known["employer"].split(", ") if known else []), emp["name"]}))
        conn.execute("INSERT INTO career_sites (host, employer, url, status, found_at, checked_at, note) "
                     "VALUES (?,?,?,?,?,?,?) ON CONFLICT(host) DO UPDATE SET employer=excluded.employer, "
                     "url=excluded.url, status=excluded.status, checked_at=excluded.checked_at, note=excluded.note",
                     (host, employers, url, status, now(), now(), note))
        _queue_redirect(conn, host, employers, url, note)
    conn.commit()
    return counts


def check(conn, workers: int = 8) -> dict:
    """Test the waiting sites, several at once: each is a different site, so
    every site still sees one slow visitor. Each answer is saved as it arrives."""
    from concurrent.futures import ThreadPoolExecutor, as_completed
    rows = conn.execute("SELECT * FROM career_sites WHERE status IN ('needs_access','unreachable') "
                        "AND requested_at IS NOT NULL").fetchall()
    out: dict[str, int] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(probe, r["host"], r["url"], Fetcher(default_retries=0)): r for r in rows}
        for done in as_completed(jobs):
            r = jobs[done]
            status, note = done.result()
            conn.execute("UPDATE career_sites SET status=?, note=?, checked_at=? WHERE host=?",
                         (status, note, now(), r["host"]))
            _queue_redirect(conn, r["host"], r["employer"], r["url"], note)
            conn.commit()
            out[status] = out.get(status, 0) + 1
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("-n", type=int, default=80)
    a = sub.add_parser("add"); a.add_argument("file")
    q = sub.add_parser("pending"); q.add_argument("--mark-requested", action="store_true")
    sub.add_parser("check")
    sub.add_parser("status")
    args = ap.parse_args()
    conn = connect()
    f = Fetcher(default_retries=0)
    if args.cmd == "plan":
        for item in plan(conn, args.n):
            print(json.dumps(item))
    elif args.cmd == "add":
        print(add(conn, json.load(open(args.file)), f))
    elif args.cmd == "pending":
        # A site that only redirects elsewhere is approved already; its target is what to request.
        rows = conn.execute("SELECT host, employer FROM career_sites WHERE status='needs_access' "
                            "AND COALESCE(note,'') NOT LIKE 'redirects to%' ORDER BY host").fetchall()
        for r in rows:
            print(f"{r['host']}\t{r['employer']}")
        if args.mark_requested:
            conn.execute("UPDATE career_sites SET requested_at=? WHERE status='needs_access'", (now(),))
            conn.commit()
    elif args.cmd == "check":
        print(check(conn))
    elif args.cmd == "status":
        for r in conn.execute("SELECT status, COUNT(*) c FROM career_sites GROUP BY status ORDER BY c DESC"):
            print(f"{r['status']}: {r['c']}")


if __name__ == "__main__":
    main()
