"""Work out which web searches this run should make to find new employers.

The crawler can only read job boards it already knows about, and it has no
search access of its own. So each run starts with a search round, done by
whoever runs it (Claude, with its web search), using the queries this script
proposes from the database:

  * peers of the employers producing the strongest open matches
  * job families with few strong open matches, by their best titles

Queries already run are skipped. Results go into tools/import_search_results.py.

Usage: python tools/search_plan.py [-n 14]
"""

import argparse
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jobhunt.config.taxonomy import FAMILIES      # noqa: E402

ATS_DOMAINS = ["job-boards.greenhouse.io", "boards.greenhouse.io", "jobs.lever.co",
               "jobs.ashbyhq.com", "apply.workable.com"]

# What a "peer" search looks like for each kind of employer.
PEER_QUERIES = {
    "university": ["university research center New York research assistant",
                   "nonprofit research institute New York research associate",
                   "public university foundation New York program coordinator"],
    "research_institute": ["nonprofit research institute New York research associate",
                           "policy research organization New York coordinator",
                           "foundation New York program associate"],
    "foundation_research": ["foundation New York program associate", "think tank research assistant remote"],
    "indie_film": ["independent film distributor coordinator New York",
                   "film sales and acquisitions coordinator", "documentary distribution company jobs"],
    "publisher": ["digital publisher New York editorial assistant", "newsroom research assistant New York",
                  "book publisher editorial assistant New York"],
    "digital_media": ["digital media company New York video producer associate",
                      "newsletter media company New York producer"],
    "nonprofit_tech": ["remote nonprofit coordinator United States", "open knowledge nonprofit remote program coordinator"],
    "creative_agency": ["creative studio New York production coordinator", "branded content studio New York coordinator"],
    "ai_media": ["generative AI video company New York creative", "AI creative studio associate New York"],
    "streaming": ["streaming service New York programming coordinator"],
    "talent_management": ["talent management company New York coordinator", "casting office assistant New York"],
}
LOCATION_HINT = {"remote": "remote United States", "nyc": "New York"}


def plan(n: int) -> list[dict]:
    conn = sqlite3.connect(ROOT / "data" / "jobs.db"); conn.row_factory = sqlite3.Row
    done = {r["query"].lower() for r in conn.execute("SELECT query FROM searches WHERE channel='websearch'")}
    out: list[dict] = []

    def add(q: str, why: str) -> None:
        if q.lower() not in done and all(q.lower() != o["query"].lower() for o in out):
            out.append({"query": q, "allowed_domains": ATS_DOMAINS, "why": why})

    # 1. Peers of the employers with the most strong open matches.
    top = conn.execute(
        "SELECT j.company, COALESCE(e.industry,'') ind, COUNT(*) c FROM jobs j "
        "LEFT JOIN employers e ON e.name = j.company "
        "WHERE j.verification_status IN ('LIVE_CONFIRMED','LIKELY_LIVE') "
        "AND j.tier IN ('APPLY_NOW','APPLY_GOOD_FIT') GROUP BY j.company ORDER BY c DESC LIMIT 10").fetchall()
    for r in top:
        for q in PEER_QUERIES.get(r["ind"], []):
            add(q, f"peers of {r['company']} ({r['c']} strong open jobs)")

    # 2. Families with few strong open matches: search their best titles.
    counts = {r["family"]: r["c"] for r in conn.execute(
        "SELECT family, COUNT(*) c FROM jobs WHERE verification_status IN ('LIVE_CONFIRMED','LIKELY_LIVE') "
        "AND tier IN ('APPLY_NOW','APPLY_GOOD_FIT') GROUP BY family")}
    # Round-robin across families (thinnest first) so one family can't take the
    # whole round; on-set production work is never remote, so skip that variant.
    queues = []
    for fam, meta in sorted(FAMILIES.items(), key=lambda kv: counts.get(kv[0], 0)):
        q = []
        for title in meta["titles"][:12]:
            if "remote" in title:
                variants = [title]
            elif fam == "physical_production":
                variants = [f"{title} New York"]
            else:
                variants = [f"{title} New York", f"{title} remote"]
            # Drop searches already run here, so a family keeps its turn.
            q += [v for v in variants if v.lower() not in done]
        queues.append((fam, q))
    while any(q for _, q in queues):
        for fam, q in queues:
            if q:
                add(q.pop(0), f"{fam} has {counts.get(fam, 0)} strong open matches")

    # Interleave the two kinds so a short run gets some of each.
    peers = [o for o in out if o["why"].startswith("peers")]
    gaps = [o for o in out if not o["why"].startswith("peers")]
    mixed = [x for pair in zip(peers, gaps) for x in pair] + peers[len(gaps):] + gaps[len(peers):]
    return mixed[:n]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=14)
    for item in plan(ap.parse_args().n):
        print(json.dumps(item))
