"""Command line entry points.

    python -m jobhunt.cli seed            # load the employer universe
    python -m jobhunt.cli crawl [-n 40]   # one crawl iteration
    python -m jobhunt.cli run [-i 12]     # the full loop until plateau
    python -m jobhunt.cli ingest FILE     # ingest externally discovered postings
    python -m jobhunt.cli verify [-n 60]  # re-verify pending postings
    python -m jobhunt.cli report          # regenerate the six deliverables
    python -m jobhunt.cli stats           # funnel summary
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .db import connect
from .fetch import Fetcher
from .ingest import ingest_file
from .loop import IterationStats, run, run_iteration, seed_employers, verify_pending
from .reports import generate_all


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="jobhunt")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("seed")
    c = sub.add_parser("crawl"); c.add_argument("-n", "--employers", type=int, default=40)
    r = sub.add_parser("run"); r.add_argument("-i", "--iterations", type=int, default=12)
    r.add_argument("-n", "--employers", type=int, default=40)
    r.add_argument("--directory-batch", type=int, default=150,
                   help="new employers to add from the NYC directories before crawling")
    r.add_argument("--recrawl", action="store_true",
               help="re-list every board now, ignoring the 3-day revisit interval")
    g = sub.add_parser("ingest"); g.add_argument("file")
    v = sub.add_parser("verify"); v.add_argument("-n", "--limit", type=int, default=60)
    v.add_argument("--min-score", type=float, default=55.0)
    v.add_argument("--recheck-hours", type=float, default=24.0,
               help="re-verify live rows whose verdict is older than this")
    rep = sub.add_parser("report"); rep.add_argument("--preamble", default="")
    sub.add_parser("stats")
    sub.add_parser("rescore")
    sub.add_parser("dedupe")
    sub.add_parser("enrich")
    pb = sub.add_parser("probe-boards"); pb.add_argument("-n", "--limit", type=int, default=400)

    a = p.parse_args(argv)
    conn = connect()

    if a.cmd == "seed":
        print(f"seeded {seed_employers(conn)} new employers")
    elif a.cmd == "crawl":
        s = run_iteration(conn, Fetcher(), iteration=_next_iter(conn), employer_budget=a.employers,
                          reason="manual crawl invocation")
        print(f"candidates={s.candidates} admitted={s.admitted} verified={s.verified}")
    elif a.cmd == "run":
        if a.recrawl:
            conn.execute("UPDATE employers SET last_checked=NULL")
            conn.commit()
        # New employers every run: the next batch from the public NYC directories.
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
        import directories
        print(f"directories: {directories.fetch()}")
        added = directories.import_batch(conn, a.directory_batch)
        print(f"directories: added {len(added)} new NYC employers")
        run(max_iterations=a.iterations, employer_budget=a.employers)
        # What the next careers-site round has to do (see tools/career_sites.py).
        todo = conn.execute("SELECT COUNT(*) FROM employers WHERE COALESCE(ats_provider,'') IN ('','company_site') "
                            "AND COALESCE(careers_url,'')='' AND careers_lookup_at IS NULL").fetchone()[0]
        waiting = conn.execute("SELECT COUNT(*) FROM career_sites WHERE status='needs_access'").fetchone()[0]
        print(f"careers sites: {todo} employers still to look up; {waiting} sites waiting for access approval")
    elif a.cmd == "ingest":
        print(ingest_file(a.file, conn))
    elif a.cmd == "verify":
        stats = IterationStats(iteration=_next_iter(conn) - 1)
        verify_pending(conn, Fetcher(), stats, limit=a.limit, min_score=a.min_score,
                       recheck_hours=a.recheck_hours)
        print(f"verified {stats.verified}")
    elif a.cmd == "report":
        for path in generate_all(preamble=a.preamble):
            print(path)
    elif a.cmd == "enrich":
        from .enrich import enrich_missing
        print(enrich_missing(conn, Fetcher()))
    elif a.cmd == "dedupe":
        from .pipeline import dedupe_all
        print(f"removed {dedupe_all(conn)} duplicate rows")
    elif a.cmd == "rescore":
        from .pipeline import rescore_all
        print(rescore_all(conn))
    elif a.cmd == "probe-boards":
        from .slugprobe import probe_all
        print(probe_all(conn, Fetcher(default_retries=0), limit=a.limit,
                        iteration=_next_iter(conn)))
    elif a.cmd == "stats":
        for q, label in [("SELECT verification_status k, COUNT(*) c FROM jobs GROUP BY k", "verification"),
                         ("SELECT tier k, COUNT(*) c FROM jobs GROUP BY k", "tier"),
                         ("SELECT family k, COUNT(*) c FROM jobs GROUP BY k", "family")]:
            print(f"-- {label}")
            for row in conn.execute(q):
                print(f"   {row['k']}: {row['c']}")
    conn.close()
    return 0


def _next_iter(conn) -> int:
    row = conn.execute("SELECT MAX(iteration) m FROM iterations").fetchone()
    return (row["m"] or 0) + 1


if __name__ == "__main__":
    sys.exit(main())
