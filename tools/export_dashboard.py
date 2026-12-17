"""Export the job database as the dashboard's data files.

Writes three JSON files (one array, a record per line) into out/dashboard/:
  jobs.json       every stored posting with its score, tier and live status
  runs.json       one row per crawl iteration (postings seen / admitted / verified)
  employers.json  watched employers with their board and how many jobs they have

Usage: python tools/export_dashboard.py
"""

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jobhunt.normalize import HoursEstimate          # noqa: E402
from jobhunt.score import effective_income           # noqa: E402

OUT = ROOT / "out" / "dashboard"
FAMILY = {
    "entertainment_development": "Entertainment development",
    "physical_production": "Production",
    "ai_creative_production": "AI & creative media",
    "research_writing": "Research & writing",
    "content_media": "Content & media",
    "freedom_professional": "Flexible professional",
    "creative_bridge": "Fashion, casting & studio",
    "steady_support": "Steady support",
}
TIER = {"APPLY_NOW": "Apply now", "APPLY_GOOD_FIT": "Good fit", "STRETCH": "Stretch",
        "PART_TIME": "Part-time", "RESEARCH_ONLY": "Research only", "REJECT": "Rejected"}
STATUS = {"LIVE_CONFIRMED": "Live", "LIKELY_LIVE": "Likely live",
          "UNCERTAIN": "Unverified", "DEAD": "Closed"}
ARR = {"remote": "Remote", "hybrid": "Hybrid", "onsite": "On-site"}


def _hours(text: str) -> tuple[float | None, float | None]:
    import re
    m = re.match(r"\s*(\d+)(?:-(\d+))?", text or "")
    if not m:
        return None, None
    lo = float(m.group(1)); hi = float(m.group(2) or m.group(1))
    return lo, hi


def _write(name: str, rows: list[dict]) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / name
    p.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
    return p


def main() -> None:
    conn = sqlite3.connect(ROOT / "data" / "jobs.db"); conn.row_factory = sqlite3.Row
    jobs = []
    for r in conn.execute("SELECT * FROM jobs ORDER BY score DESC"):
        lo, hi = _hours(r["estimated_hours"])
        income = None
        if lo is not None:
            income = effective_income(r["salary_min"], r["salary_max"],
                                      HoursEstimate(lo, hi, r["hours_confidence"] or "", []),
                                      r["salary_text"] or "")
        url = r["application_url"] or r["official_job_url"] or ""
        why = ""
        if r["verification_status"] == "DEAD":
            why = "Closed: " + (r["verification_evidence"] or "")[:90]
        elif r["tier"] == "REJECT":
            why = next((w for w in json.loads(r["score_breakdown"] or "{}").get("rationale", [])
                        if w.startswith("out of scope")), "Score below 40")
        jobs.append({
            "job_id": r["job_id"],
            "title": r["title"],
            "company": r["company"],
            "score": r["score"],
            "tier": TIER.get(r["tier"], r["tier"]),
            "status": STATUS.get(r["verification_status"], r["verification_status"]),
            "family": FAMILY.get(r["family"], r["family"]),
            "location": r["location"],
            "arrangement": ARR.get(r["remote_status"], "Unknown"),
            "employment": (r["employment_type"] or "unknown").replace("_", "-"),
            "pay": r["salary_text"] or "UNKNOWN",
            "pay_per_year": income,
            "hours": r["estimated_hours"],
            "hours_mid": round((lo + hi) / 2, 1) if lo is not None else None,
            "hours_confidence": r["hours_confidence"],
            "acting_fit": r["acting_schedule_compatibility"],
            "red_flags": "; ".join(json.loads(r["red_flags"] or "[]")),
            "why_excluded": why,
            "url": url if url.startswith(("https://", "http://")) else "",
            "date_posted": r["date_posted"],
            "verified_at": r["verification_timestamp"],
            "first_seen": r["first_seen"],
        })
    runs = [{"iteration": r["iteration"], "started_at": r["started_at"],
             "postings_seen": r["candidates"] or 0, "admitted": r["admitted"] or 0,
             "verified": r["verified"] or 0}
            for r in conn.execute("SELECT * FROM iterations ORDER BY iteration")]
    live = {}
    for r in conn.execute("SELECT company, COUNT(*) c FROM jobs WHERE verification_status IN "
                          "('LIVE_CONFIRMED','LIKELY_LIVE') AND tier<>'REJECT' GROUP BY company"):
        live[r["company"]] = r["c"]
    emps = [{"employer": r["name"], "industry": r["industry"] or "",
             "board": r["ats_provider"] or "none found",
             "status": r["check_status"] or "", "live_jobs": live.get(r["name"], 0),
             "last_checked": r["last_checked"] or ""}
            for r in conn.execute("SELECT * FROM employers ORDER BY name")]
    for name, rows in (("jobs.json", jobs), ("runs.json", runs), ("employers.json", emps)):
        p = _write(name, rows)
        print(f"{p.relative_to(ROOT)}: {len(rows)} rows, {p.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
