"""Add new New York City employers from public directories, a fresh batch every run.

Sources (public, downloadable, robots.txt allows them):
  * IRS Exempt Organizations Business Master File, New York file
    (https://www.irs.gov/pub/irs-soi/eo_ny.csv): every New York nonprofit with
    its ZIP code, NTEE activity code and revenue.
  * NYC Department of Cultural Affairs directory, NYC Open Data u35m-9t32
    (https://data.cityofnewyork.us/resource/u35m-9t32.json): cultural organizations.

Each run adds the next N organizations not yet on the employer list, largest first:
NYC ZIP codes only, in the activity groups that fit the two lanes (arts & culture,
education, recreation, youth, community and membership organizations), with enough
revenue to employ staff. Their job boards are then guessed on the public job-board
services by the crawler's board probe, and the rest join the careers-site lookup.

Usage:
  python tools/directories.py fetch            # (re)download, at most monthly
  python tools/directories.py import -n 150    # add the next 150 employers
  python tools/directories.py status
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jobhunt.db import connect                  # noqa: E402
from jobhunt.fetch import Fetcher               # noqa: E402
from jobhunt.loop import add_employer, employer_id   # noqa: E402

DIR = ROOT / "data" / "directories"
IRS_URL = "https://www.irs.gov/pub/irs-soi/eo_ny.csv"
DCLA_URL = "https://data.cityofnewyork.us/resource/u35m-9t32.json?$limit=50000"
MAX_AGE_DAYS = 30

# The five boroughs by ZIP prefix (Manhattan, Staten Island, Bronx, Queens, Brooklyn).
NYC_ZIP = ("100", "101", "102", "103", "104", "111", "112", "113", "114", "116")
# NTEE major groups that fit the lanes, and how they are labelled.
NTEE = {"A": "arts & culture nonprofit", "B": "education nonprofit", "N": "recreation & sports nonprofit",
        "O": "youth development nonprofit", "S": "community & membership organization"}
MIN_REVENUE = 750_000            # below this an organization rarely has paid office or front-desk staff
# Not employers in any useful sense: benefit trusts, pension and construction funds.
NOT_EMPLOYER = re.compile(r"\b(TR|TRUST|BENEFIT|BENEFITS|PENSION|WELFARE|ANNUITY|CONSTRUCTION FUND|"
                          r"RETIREMENT|HOLDING|HOLDINGS|PROPERTIES|CEMETERY|PTA|PARENT TEACHER)\b")

_SMALL = {"of", "the", "and", "for", "in", "at", "on", "a", "an", "to", "de", "la", "by", "with"}
_KEEP_UPPER = {"NYC", "NY", "USA", "YMCA", "YWCA", "CUNY", "SUNY", "PS", "IS", "MS", "HS", "LGBT", "LGBTQ",
               "AIDS", "II", "III", "IV", "BAM", "MOMA", "PEN", "NYU", "WNYC", "HBO", "UJA"}


def nice_name(raw: str) -> str:
    """'THE METROPOLITAN MUSEUM OF ART INC' -> 'The Metropolitan Museum of Art'."""
    s = re.sub(r"\s+", " ", raw or "").strip(" ,.")
    s = re.sub(r"^(TRUSTEES OF |THE )+", "", s, flags=re.I)
    s = re.sub(r"[ ,]+(INC|INCORPORATED|LTD|LLC)\.?$", "", s, flags=re.I)
    words = []
    for i, w in enumerate(s.split(" ")):
        up = w.upper()
        if up in _KEEP_UPPER:
            words.append(up)
        elif i and w.lower() in _SMALL:
            words.append(w.lower())
        else:
            words.append(w[:1].upper() + w[1:].lower())
    return " ".join(words)


def fetch(force: bool = False) -> dict:
    DIR.mkdir(parents=True, exist_ok=True)
    f = Fetcher(cache=False, default_retries=1)
    f.timeout = 180
    out = {}
    for name, url in (("eo_ny.csv", IRS_URL), ("dcla.json", DCLA_URL)):
        path = DIR / name
        if path.exists() and not force and time.time() - path.stat().st_mtime < MAX_AGE_DAYS * 86400:
            out[name] = "fresh"
            continue
        r = f.get(url)
        if r.ok and r.text:
            path.write_text(r.text)
            out[name] = f"downloaded ({len(r.text) // 1024} KB)"
        else:
            out[name] = f"failed: {r.reason or r.status}"
    return out


def candidates() -> list[dict]:
    """Every organization the directories offer, best first."""
    rows: dict[str, dict] = {}
    irs = DIR / "eo_ny.csv"
    if irs.exists():
        for r in csv.DictReader(io.StringIO(irs.read_text(errors="ignore"))):
            ntee = (r.get("NTEE_CD") or "").strip()
            if not ntee or ntee[0] not in NTEE or not (r.get("ZIP") or "").startswith(NYC_ZIP):
                continue
            rev = int(r.get("REVENUE_AMT") or 0)
            if rev < MIN_REVENUE or NOT_EMPLOYER.search(r["NAME"]):
                continue
            # A name cut short in the IRS file ("THE HEALTH SCIENCE CENTER AT") or a
            # donor fund names no employer anyone could look up.
            if re.search(r"\b(AT|OF|FOR|AND|THE|&|IN|TO|FUND)$", r["NAME"].strip()):
                continue
            name = nice_name(r["NAME"])
            rows[employer_id(name)] = {"name": name, "revenue": rev, "industry": NTEE[ntee[0]],
                                       "source": "directory: IRS nonprofit list",
                                       "why": f"NYC nonprofit ({NTEE[ntee[0]]}), yearly revenue about "
                                              f"${rev / 1e6:,.1f}M (IRS exempt-organization list)"}
    dcla = DIR / "dcla.json"
    if dcla.exists():
        for r in json.loads(dcla.read_text()):
            name = nice_name(r.get("organization_name") or "")
            if not name:
                continue
            key = employer_id(name)
            if key in rows:
                rows[key]["why"] += "; on the NYC Cultural Affairs directory"
                rows[key]["revenue"] *= 1.25          # city-recognised cultural organizations first
            else:
                rows[key] = {"name": name, "revenue": 0, "industry": "cultural organization",
                             "source": "directory: NYC Cultural Affairs",
                             "why": f"cultural organization in {r.get('borough') or 'NYC'} "
                                    "(NYC Department of Cultural Affairs directory)"}
    return sorted(rows.values(), key=lambda c: -c["revenue"])


_ALIASES = [(r"\bcity university of new york\b", "cuny"), (r"\bstate university of new york\b", "suny"),
            (r"\bnew york city\b", "nyc"), (r"\bsaint\b", "st"), (r"\bof the\b", ""), (r"\bof\b", "")]


def _norm(name: str) -> str:
    s = re.sub(r"^(the|trustees of)\s+", "", (name or "").lower())
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    for pat, rep in _ALIASES:
        s = re.sub(pat, rep, s)
    return re.sub(r"\s+", " ", s).strip()


def import_batch(conn, n: int) -> list[str]:
    rows = conn.execute("SELECT employer_id, name FROM employers").fetchall()
    known = {r[0] for r in rows}
    # Near-duplicates: "New York Public Library Astor Lenox and Tilden Foundations"
    # is the "New York Public Library" already on the list.
    names = [_norm(r[1]) for r in rows if len(_norm(r[1])) >= 10]
    added = []
    for c in candidates():
        if len(added) >= n:
            break
        if employer_id(c["name"]) in known:
            continue
        cn = _norm(c["name"])
        if any(cn.startswith(k) or k.startswith(cn) for k in names):
            continue
        if add_employer(conn, c["name"], industry=c["industry"], why=c["why"], source=c["source"]):
            added.append(c["name"])
    conn.commit()
    return added


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    fp = sub.add_parser("fetch"); fp.add_argument("--force", action="store_true")
    ip = sub.add_parser("import"); ip.add_argument("-n", type=int, default=150)
    sub.add_parser("status")
    a = ap.parse_args()
    if a.cmd == "fetch":
        print(fetch(a.force))
        return
    conn = connect()
    if a.cmd == "import":
        added = import_batch(conn, a.n)
        print(f"added {len(added)} employers from the directories")
        for name in added[:25]:
            print("  +", name)
    else:
        known = {r[0] for r in conn.execute("SELECT employer_id FROM employers")}
        allc = candidates()
        left = sum(1 for c in allc if employer_id(c["name"]) not in known)
        print(f"directory organizations: {len(allc)}; not yet on the employer list: {left}")


if __name__ == "__main__":
    main()
