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
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jobhunt.config.taxonomy import FAMILIES      # noqa: E402
from jobhunt.score import penalties               # noqa: E402

ATS_DOMAINS = ["job-boards.greenhouse.io", "boards.greenhouse.io", "jobs.lever.co",
               "jobs.ashbyhq.com", "apply.workable.com",
               # Services whose boards sit on their own hosts: boards found here are
               # queued for access approval (see tools/career_sites.py).
               "ats.rippling.com", "jobs.gem.com", "applytojob.com", "bamboohr.com",
               "breezy.hr", "recruitee.com", "jobs.jobvite.com"]

# Kinds of New York employer, paired with lane titles so the search round
# always has queries it has not run yet.
SECTORS = ["fashion brand", "theater", "museum", "art gallery", "publishing house", "music label",
           "film production company", "television network", "advertising agency", "design studio",
           "photo studio", "beauty brand", "hotel", "university", "private school", "charter school",
           "nonprofit", "foundation", "membership club", "real estate", "fitness studio", "library",
           "performing arts center", "talent agency", "casting office", "event venue", "architecture firm",
           "media company", "luxury retail", "dance company"]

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


# Industry boards that block automated readers: searched through the search
# index only, for creative-bridge and production roles (see import_search_results).
BOARD_DOMAINS = ["backstage.com", "mandy.com"]
BOARD_FAMILIES = ("creative_bridge", "physical_production")


def board_plan(n: int) -> list[dict]:
    conn = sqlite3.connect(ROOT / "data" / "jobs.db"); conn.row_factory = sqlite3.Row
    done = {r["query"].lower() for r in conn.execute("SELECT query FROM searches WHERE channel='boards'")}
    out = []
    titles = [t for fam in BOARD_FAMILIES for t in FAMILIES[fam]["titles"][:12]]
    for t in titles:
        q = f"{t} New York"
        if q.lower() not in done and len(out) < n:
            out.append({"query": q, "allowed_domains": BOARD_DOMAINS, "channel": "boards",
                        "why": "industry boards (search index only)"})
    return out


def plan(n: int, focus: set[str] | None = None) -> list[dict]:
    """focus: job families to search for this round (e.g. {"creative_bridge"}); None = all."""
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
        if focus and fam not in focus:
            continue
        q = []
        for title in meta["titles"][:12]:
            if "remote" in title:
                variants = [title]
            elif fam in ("physical_production", "creative_bridge", "steady_support"):   # in-person work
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

    # 3. The roles of the current strong matches, to find other employers hiring them.
    strong_rows = conn.execute(
        "SELECT title, company, remote_status, family FROM jobs WHERE verification_status='LIVE_CONFIRMED' "
        "AND tier IN ('APPLY_NOW','APPLY_GOOD_FIT') ORDER BY score DESC").fetchall()
    for r in strong_rows:
        if focus and r["family"] not in focus:
            continue
        core = core_title(r["title"])
        if core:
            add(f"{core} New York", f"same role as a strong match at {r['company']}")
            if r["remote_status"] == "remote":
                add(f"{core} remote", f"same role as a strong match at {r['company']}")

    # 3b. Lane titles in each kind of New York employer: a near-endless supply of
    #     queries that reach employers the role-only searches never surface.
    lane_titles = [t for fam in ("creative_bridge", "steady_support") if not focus or fam in focus
                   for t in FAMILIES[fam]["titles"][:10]]
    for i, sector in enumerate(SECTORS):
        for t in lane_titles[i % 3::3][:4]:
            add(f"{t} {sector} New York", f"sector sweep: {sector}")

    # 4. Titles learned from good matches, where they still pass today's rules.
    for t in ([] if focus else json.load(open(ROOT / "data" / "learned_titles.json"))):
        core = core_title(t)
        if core and len(core.split()) <= 4:      # longer ones are one employer's wording
            add(f"{core} New York", "title learned from earlier good matches")

    # Take turns between the four sources so every round gets some of each.
    kinds = {"peers": [], "same role": [], "learned": [], "families": [], "sectors": []}
    for o in out:
        k = ("peers" if o["why"].startswith("peers") else "same role" if o["why"].startswith("same role")
             else "learned" if o["why"].startswith("title learned")
             else "sectors" if o["why"].startswith("sector sweep") else "families")
        kinds[k].append(o)
    mixed = []
    while any(kinds.values()) and len(mixed) < n:
        for k in ("sectors", "same role", "families", "learned", "peers"):
            if kinds[k] and len(mixed) < n:
                mixed.append(kinds[k].pop(0))
    return mixed


_NOISE = re.compile(r"\b(remote|hybrid|on-?site|nyc|new york|us|usa|united states|temporary|temp|contract|"
                    r"full[- ]time|part[- ]time|entry[- ]level|online|flexible|hours|i{1,3}|\d+)\b", re.I)


def core_title(title: str) -> str | None:
    """The role in a posting title, without location, contract or team qualifiers.

    "Project Coordinator (Remote, US) - Brand Team" -> "project coordinator".
    Returns None for titles today's scoring rules penalise, so the plan never
    searches for more of what the candidate shouldn't do."""
    t = re.split(r"\s[-–—|]\s|[(|,:]", title or "")[0]
    t = re.sub(r"\s+", " ", _NOISE.sub(" ", t)).strip(" -–").lower()
    words = t.split()
    if not 2 <= len(words) <= 5:
        return None
    if penalties(t, "", "full_time", None)[0] > 0:
        return None
    # Analyst titles are the close neighbours of the work the candidate is leaving.
    if re.search(r"\banalyst\b|\bops\b|\boperations analyst\b", t):
        return None
    return t


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=14)
    ap.add_argument("--focus", default="", help="comma-separated job families to search this round")
    ap.add_argument("--boards", action="store_true",
                    help="plan searches of Backstage and Mandy (search index only) instead")
    args = ap.parse_args()
    focus = {x.strip() for x in args.focus.split(",") if x.strip()} or None
    for item in (board_plan(args.n) if args.boards else plan(args.n, focus)):
        print(json.dumps(item))
