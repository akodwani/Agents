"""Fetch the full posting text for rows that were stored from a title-only listing.

Some board listings (Workday's above all) return titles and locations but no
description. Scoring a job from its title and family priors alone is
overconfident: a "Program Assistant" can be part-time, a "Coordinator" can
require weekend events. Every such row is filled from the ATS's own posting
endpoint before it is scored for real.
"""

from __future__ import annotations

import json
import re
import sqlite3

from .extract import html_to_text
from .fetch import Fetcher
from .verify import _GH, _LEVER, _WORKDAY

THIN = 200          # characters: below this a description is treated as missing


def _workday(url: str, f: Fetcher) -> dict | None:
    m = _WORKDAY.search(url or "")
    if not m:
        return None
    tenant, wd, site, path = m[1], m[2], m[3], m[4]
    r = f.get(f"https://{tenant}.{wd}.myworkdayjobs.com/wday/cxs/{tenant}/{site}/job/{path}", retries=1)
    if not r.ok:
        return None
    try:
        info = (json.loads(r.text) or {}).get("jobPostingInfo") or {}
    except ValueError:
        return None
    if not info.get("jobDescription"):
        return None
    out = {"description": html_to_text(info["jobDescription"], limit=12000)}
    tt = info.get("timeType") or ""
    if tt:
        # Keep the structured fact in the text so a later rescore sees it too.
        out["description"] = f"Time type: {tt}.\n" + out["description"]
        out["employment_type_raw"] = tt
    if info.get("startDate"):
        out["date_posted"] = info["startDate"][:10]
    if info.get("location"):
        out["location"] = info["location"]
    return out


def _greenhouse(url: str, f: Fetcher) -> dict | None:
    m = _GH.search(url or "")
    if not m:
        return None
    r = f.get(f"https://boards-api.greenhouse.io/v1/boards/{m[1]}/jobs/{m[2]}", retries=1)
    if not r.ok:
        return None
    try:
        d = json.loads(r.text) or {}
    except ValueError:
        return None
    import html as _h
    content = _h.unescape(d.get("content") or "")
    return {"description": html_to_text(content, limit=12000)} if content else None


def _lever(url: str, f: Fetcher) -> dict | None:
    m = _LEVER.search(url or "")
    if not m:
        return None
    r = f.get(f"https://api.lever.co/v0/postings/{m[1]}/{m[2]}", retries=1)
    if not r.ok:
        return None
    try:
        d = json.loads(r.text) or {}
    except ValueError:
        return None
    parts = [d.get("descriptionPlain") or ""]
    for lst in d.get("lists") or []:
        parts.append(lst.get("text", ""))
        parts.append(html_to_text(lst.get("content", ""), limit=4000))
    parts.append(d.get("additionalPlain") or "")
    text = "\n".join(p for p in parts if p).strip()
    out = {"description": text[:12000]} if text else None
    if out and (d.get("categories") or {}).get("commitment"):
        out["employment_type_raw"] = d["categories"]["commitment"]
        out["description"] = f"Commitment: {d['categories']['commitment']}.\n" + out["description"]
    return out


FETCHERS = (_workday, _greenhouse, _lever)


def enrich_missing(conn: sqlite3.Connection, f: Fetcher, limit: int = 400) -> dict[str, int]:
    """Fill thin rows in place. Returns counts; scoring is left to the caller."""
    rows = conn.execute(
        "SELECT job_id, application_url, official_job_url FROM jobs "
        "WHERE COALESCE(LENGTH(description), 0) < ? AND verification_status <> 'DEAD' "
        "LIMIT ?", (THIN, limit)).fetchall()
    filled = 0
    for r in rows:
        url = r["official_job_url"] or r["application_url"]
        got = None
        for fn in FETCHERS:
            got = fn(url, f)
            if got is not None:
                break
        if not got:
            continue
        sets = {"description": got["description"], "raw_snapshot": got["description"][:4000]}
        if got.get("employment_type_raw"):
            et = got["employment_type_raw"].lower()
            sets["employment_type"] = ("part_time" if "part" in et else "contract"
                                       if re.search(r"contract|temp|freelance", et) else
                                       "internship" if "intern" in et else
                                       "full_time" if "full" in et else None)
        for k in ("date_posted", "location"):
            if got.get(k):
                sets[k] = got[k]
        sets = {k: v for k, v in sets.items() if v}
        conn.execute(f"UPDATE jobs SET {', '.join(k + '=?' for k in sets)} WHERE job_id=?",
                     [*sets.values(), r["job_id"]])
        filled += 1
    conn.commit()
    return {"thin_rows": len(rows), "filled": filled}
