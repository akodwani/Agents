"""Feed the job-board links found by a search round into the employer list.

Input: a JSON file {"iteration": N, "queries": [{"query": str, "results": int}],
"urls": [str, ...]} where urls are any links the searches returned. Each link
on a supported ATS is reduced to its board; a board not already watched is
confirmed to exist (and, where the ATS says, named) before its employer is
added and queued for crawling. Links that aren't job boards are ignored.

Optional "leads": [{"url", "title", "snippet", "query"}] are postings on job
boards that block automated readers (Backstage, Mandy). They cannot be opened
or checked, so each is stored from what the search result itself says, marked
"board blocks checks" (held at Research only), and never requested.

Usage: python tools/import_search_results.py results.json
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jobhunt.ats import BY_NAME, detect_ats                       # noqa: E402
from jobhunt.db import connect, now, record_search       # noqa: E402
from jobhunt.fetch import Fetcher                        # noqa: E402
from jobhunt.loop import _board_name, add_employer       # noqa: E402
from jobhunt.slugprobe import _ambiguous                 # noqa: E402

CHECKABLE = {"greenhouse", "lever", "ashby", "workable"}
# Boards on their own hosts: the employer is added and its host queued for approval.
QUEUE_FOR_ACCESS = {"jazzhr", "rippling", "gem", "bamboohr", "breezy", "recruitee", "jobvite", "pinpoint", "teamtailor"}


def queue_site(conn, employer: str, url: str) -> None:
    from urllib.parse import urlparse
    host = urlparse(url).netloc.lower()
    known = conn.execute("SELECT employer FROM career_sites WHERE host=?", (host,)).fetchone()
    if known:
        return
    conn.execute("INSERT INTO career_sites (host, employer, url, status, found_at, note) VALUES (?,?,?,?,?,?)",
                 (host, employer, url, "needs_access", now(), "job board found by the search round"))
# A single posting on a board that blocks automated readers, as its URL looks
# in search results. Category pages, profiles and articles don't match.
import re                                                # noqa: E402
LEAD_BOARDS = {
    "backstage": re.compile(r"^https://www\.backstage\.com/casting/(?!open-casting-calls/)[a-z0-9-]+-\d+/(?:[a-z0-9-]+-\d+/)?$"),
    "mandy": re.compile(r"^https://www\.mandy\.com/(?:[a-z]{2}/)?jobs?/(?!crew/|general-staff|search)[^?#]*\d{4,}[^?#]*$"),
}
_NYC = re.compile(r"\b(new york|nyc|manhattan|brooklyn|queens|bronx|staten island)\b", re.I)
# Boards that re-post other companies' jobs: the brief wants the employer's own link.
AGGREGATORS = {"jobgether", "workana-premium", "workana", "pavago", "remote-raven", "pearltalent"}
# Boards tied to an employer under caution (see employers.notes "CAUTION:").
CAUTION_SKIP = {"destinationknot"}


def main(path: str) -> None:
    data = json.load(open(path))
    it = int(data.get("iteration", 0))
    conn = connect(); f = Fetcher(default_retries=0)
    watched = {(r["ats_provider"], (r["ats_slug"] or "").lower())
               for r in conn.execute("SELECT ats_provider, ats_slug FROM employers")}
    boards = {}
    for url in data.get("urls", []):
        provider, slug = detect_ats(url)
        if provider and slug:
            boards.setdefault((provider, slug.lower()), (provider, slug))
    added, known, unverifiable, gone = [], 0, 0, 0
    for key, (provider, slug) in sorted(boards.items()):
        if key in watched:
            known += 1
            continue
        if slug.lower() in AGGREGATORS or slug.lower() in CAUTION_SKIP:
            continue
        if provider not in CHECKABLE:
            unverifiable += 1        # e.g. SmartRecruiters (robots-disallowed API), Workday (429)
            if provider in QUEUE_FOR_ACCESS:
                name = slug.replace("-", " ").replace("_", " ").title()
                if add_employer(conn, name, industry="found by web search",
                                why=f"its {provider} job board turned up in this run's search round",
                                source=f"websearch {now()[:10]}", ats_provider=provider, ats_slug=slug):
                    added.append(f"{name} ({provider}:{slug}, waiting for access)")
                    queue_site(conn, name, BY_NAME[provider].board_url(slug))
                watched.add(key)
            continue
        name = _board_name(provider, slug, f)
        if not name:
            gone += 1
            continue
        if add_employer(conn, name, industry="found by web search",
                        why="its job board turned up in this run's search round",
                        source=f"websearch {now()[:10]}", ats_provider=provider, ats_slug=slug):
            if _ambiguous(name):
                conn.execute("UPDATE employers SET notes=? WHERE name=?",
                             (f"board from search ({provider}:{slug}); AMBIGUOUS single-word name, "
                              "employer identity unconfirmed", name))
            added.append(f"{name} ({provider}:{slug})")
            watched.add(key)
    leads = import_leads(conn, data.get("leads", []))
    for q in data.get("queries", []):
        ch = q.get("channel", "websearch")
        record_search(conn, it, ch, q["query"], int(q.get("results", 0)), 0,
                      "search round; restricted to ATS hosts" if ch == "websearch"
                      else "search round; restricted to Backstage and Mandy (search index only)")
    conn.commit()
    print(f"boards in results: {len(boards)} | already watched: {known} | new employers: {len(added)} "
          f"| board gone: {gone} | not checkable: {unverifiable}")
    for a in added:
        print("  +", a)
    print(f"board leads: {leads['inserted']} stored, {leads['duplicate']} already known, "
          f"{leads['skipped']} not a single posting")


def import_leads(conn, leads: list[dict]) -> dict:
    """Store search-result postings from boards that block automated readers."""
    from jobhunt.pipeline import store                   # noqa: E402
    counts = {"inserted": 0, "duplicate": 0, "skipped": 0}
    for lead in leads:
        url = (lead.get("url") or "").split("?")[0]
        board = next((b for b, rx in LEAD_BOARDS.items() if rx.match(url)), None)
        if not board or not lead.get("title"):
            counts["skipped"] += 1
            continue
        # "Production Assistant - Production Assistant Job in 'Black Sheep'" -> "Production Assistant ('Black Sheep')"
        t = lead["title"]
        m = re.match(r"(.+?) - .+? Job in (.+)$", t)
        if m:
            title = f"{m.group(1).strip()} ({m.group(2).strip()})"
        else:
            title = re.split(r"\s+-\s+", re.sub(r"\s+(Casting Call|- Mandy.*)$", "", t))[0].strip()
        snippet = lead.get("snippet") or ""
        # Gig pay ("$150 - $300 flat rate", "$200/day") is not a salary: keep it
        # readable but out of the salary parser, which would read it as $150 a year.
        if re.search(r"flat rate|per day|/day|a day\b|per shoot", snippet, re.I):
            snippet = re.sub(r"\$\s?(\d[\d,]*)", r"\1 USD", snippet)
        place = _NYC.search(f"{lead['title']} {snippet}")
        raw = {
            "title": title,
            "company": lead.get("company") or "UNKNOWN",
            "location": "New York, NY" if place else "UNKNOWN",
            "description": snippet,
            "official_job_url": url,
            "application_url": url,
            "ats_provider": board,
            "source_discovered_from": f"search index lead ({board}) {now()[:10]}: {lead.get('query', '')}",
            "verification_status": "UNCERTAIN",
            "verification_evidence": f"{board} answers automated readers with a CAPTCHA; found through "
                                     f"search on {now()[:10]}; not opened or checked",
            "extra_red_flags": [f"board blocks checks: {board} listing found through search only; "
                                "open status, pay and hours unchecked"],
        }
        _, action = store(conn, raw)
        counts["inserted" if action == "inserted" else "duplicate"] += 1
    return counts


if __name__ == "__main__":
    main(sys.argv[1])
