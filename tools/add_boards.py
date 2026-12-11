"""Add employer boards found through web search to the watched-employer table.

Usage: python tools/add_boards.py data/ingest/boards_from_search_<date>.tsv ITERATION

Existing employers keep their own metadata; only a missing board is filled in.
Every employer touched is queued for crawling (last_checked cleared), so the
next loop iteration lists its whole board and verifies each posting.
"""

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from jobhunt.ats import BY_NAME                         # noqa: E402
from jobhunt.db import connect, record_search, upsert   # noqa: E402
from jobhunt.loop import add_employer, employer_id      # noqa: E402

# The queries that surfaced these boards (WebSearch restricted to ATS hosts).
QUERIES = [
    "development coordinator film television New York",
    "production coordinator New York studio 2026",
    "research associate remote United States media entertainment",
    "generative AI video creative associate New York",
    "editorial assistant New York magazine publisher",
    "content coordinator remote podcast documentary",
    "script coordinator OR story coordinator OR development assistant New York production company",
    "documentary production company New York associate producer coordinator jobs",
    "museum OR nonprofit OR foundation research coordinator New York 35 hours",
    "AI video startup creative producer generalist New York in-office",
    "streaming network acquisitions coordinator OR programming coordinator New York",
    "remote research analyst knowledge management documentation coordinator United States entry level",
    "film distribution company New York coordinator acquisitions OR marketing OR festival",
    "remote content writer OR researcher full-time 4-day work week United States",
    "talent management OR casting company New York coordinator assistant jobs",
    "post production coordinator New York full-time staff",
]


# Boards found by slug probe that search later showed belong to a different
# company of the same name. The right board replaces the wrong one.
CORRECTIONS = {
    "Neon": ("workable", "neon-rated",
             "board corrected: workable:neon belonged to another company named Neon; "
             "the distributor's board is workable:neon-rated (found via search 2026-12-11)"),
}


def main(path: str, iteration: int) -> None:
    conn = connect()
    added = filled = skipped = 0
    for name, (prov, slug, note) in CORRECTIONS.items():
        eid = employer_id(name)
        if conn.execute("SELECT 1 FROM employers WHERE employer_id=?", (eid,)).fetchone():
            upsert(conn, "employers", {"employer_id": eid, "ats_provider": prov, "ats_slug": slug,
                                       "ats_url": BY_NAME[prov].board_url(slug), "notes": note},
                   "employer_id")
            conn.execute("UPDATE employers SET last_checked=NULL WHERE employer_id=?", (eid,))
            # Jobs ingested from the wrong board are another company's: remove them
            # rather than keep them under this employer's name.
            gone = conn.execute("DELETE FROM jobs WHERE company=? AND application_url LIKE ?",
                                (name, f"%apply.workable.com/{name.lower()}/%")).rowcount
            print(f"  removed {gone} job(s) misattributed from the wrong board")
            print(f"corrected board for {name} -> {prov}:{slug}")
    for row in csv.DictReader(open(path), delimiter="\t"):
        name, prov, slug = row["name"], row["provider"], row["slug"]
        if prov not in BY_NAME:
            continue
        # Same board already watched under another name?
        if conn.execute("SELECT 1 FROM employers WHERE ats_provider=? AND lower(ats_slug)=lower(?)",
                        (prov, slug)).fetchone():
            skipped += 1
            continue
        eid = employer_id(name)
        ex = conn.execute("SELECT ats_provider FROM employers WHERE employer_id=?", (eid,)).fetchone()
        if ex is None:
            add_employer(conn, name, row["industry"], why=row["why_relevant"],
                         source="websearch (ATS hosts) 2026-12-11",
                         ats_provider=prov, ats_slug=slug)
            added += 1
        elif not ex["ats_provider"] or ex["ats_provider"] == "company_site":
            upsert(conn, "employers", {"employer_id": eid, "ats_provider": prov, "ats_slug": slug,
                                       "ats_url": BY_NAME[prov].board_url(slug)}, "employer_id")
            filled += 1
        else:
            skipped += 1
            continue
        conn.execute("UPDATE employers SET last_checked=NULL WHERE employer_id=?", (eid,))
    for q in QUERIES:
        record_search(conn, iteration, "websearch", q, 10, 0,
                      "restricted to Greenhouse/Lever/Ashby/Workable hosts; used to find employer boards")
    conn.commit()
    print(f"new employers: {added}; boards filled in for existing employers: {filled}; "
          f"already watched: {skipped}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
