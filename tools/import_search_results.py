"""Feed the job-board links found by a search round into the employer list.

Input: a JSON file {"iteration": N, "queries": [{"query": str, "results": int}],
"urls": [str, ...]} where urls are any links the searches returned. Each link
on a supported ATS is reduced to its board; a board not already watched is
confirmed to exist (and, where the ATS says, named) before its employer is
added and queued for crawling. Links that aren't job boards are ignored.

Usage: python tools/import_search_results.py results.json
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jobhunt.ats import detect_ats                       # noqa: E402
from jobhunt.db import connect, now, record_search       # noqa: E402
from jobhunt.fetch import Fetcher                        # noqa: E402
from jobhunt.loop import _board_name, add_employer       # noqa: E402
from jobhunt.slugprobe import _ambiguous                 # noqa: E402

CHECKABLE = {"greenhouse", "lever", "ashby", "workable"}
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
    for q in data.get("queries", []):
        record_search(conn, it, "websearch", q["query"], int(q.get("results", 0)), 0,
                      "search round; restricted to ATS hosts")
    conn.commit()
    print(f"boards in results: {len(boards)} | already watched: {known} | new employers: {len(added)} "
          f"| board gone: {gone} | not checkable: {unverifiable}")
    for a in added:
        print("  +", a)


if __name__ == "__main__":
    main(sys.argv[1])
