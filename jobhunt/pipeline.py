"""Raw posting -> normalised, deduplicated, scored row in the database."""

from __future__ import annotations

import difflib
import json
import re
import sqlite3
import time
from typing import Any, Iterable

from .config.taxonomy import (FAMILIES, LEARNED_PATH, load_learned_titles,
                              save_learned_titles)
from .db import now, upsert
from .normalize import (identity_mismatch, location_scope, classify_family, clean, content_hash, detect_remote,
                        drain_estimate, employment_type, estimate_hours,
                        norm_company, norm_location, norm_title, parse_experience,
                        parse_salary, remote_employable_from_ny, scan_flags, temp_already_over)
from .score import effective_income, score_job, tier_for

# Source ranking: which URL we would rather send the candidate to.
URL_RANK = {
    "greenhouse": 10, "lever": 10, "ashby": 10, "workable": 9, "smartrecruiters": 9,
    "workday": 9, "icims": 8, "jobvite": 8, "bamboohr": 8, "jazzhr": 8,
    "teamtailor": 8, "recruitee": 8, "breezy": 8, "pinpoint": 8, "comeet": 8,
    "rippling": 8, "gem": 8, "company_site": 7, "employer_careers": 7,
    "aggregator": 2, "websearch": 2, "unknown": 1,
}

AGGREGATOR_HOSTS = re.compile(
    r"(linkedin\.com|indeed\.com|ziprecruiter\.com|glassdoor\.com|simplyhired|"
    r"jobs\.google|talent\.com|jooble|adzuna|builtin\.com|wellfound\.com|"
    r"angel\.co|otta\.com|welcometothejungle|dice\.com|monster\.com|"
    r"entertainmentcareers\.net|mediabistro|productionhub|staffmeup|"
    r"remoteok|weworkremotely|flexjobs|idealist\.org|mandy\.com)", re.I)

SEARCH_ENGINE_HOSTS = re.compile(r"(google\.[a-z.]+/search|bing\.com/search|duckduckgo\.com/\?q)", re.I)


def is_aggregator(url: str) -> bool:
    return bool(AGGREGATOR_HOSTS.search(url or ""))


def valid_application_url(url: str) -> bool:
    """Never let a search-engine URL become an application link."""
    return bool(url) and url.startswith("http") and not SEARCH_ENGINE_HOSTS.search(url)


def make_job_id(company: str, title: str, location: str, url: str) -> str:
    return content_hash(norm_company(company), norm_title(title), norm_location(location), url)[:20]


def dedupe_key(company: str, title: str, location: str) -> str:
    return f"{norm_company(company)}|{norm_title(title)}|{norm_location(location)}"


def build_row(raw: dict[str, Any]) -> dict[str, Any]:
    """Normalise one raw posting stub into a full jobs-table row (unscored)."""
    title = clean(raw.get("title"))
    company = clean(raw.get("company"))
    location = clean(raw.get("location"))
    desc = clean(raw.get("description"))
    resp = clean(raw.get("responsibilities"))
    quals = clean(raw.get("qualifications"))
    blob = " ".join(filter(None, [title, desc, resp, quals, clean(raw.get("salary_text"))]))

    family, film_rel, _ = classify_family(title, blob)
    et = employment_type(blob, raw.get("employment_type_raw", ""), title)
    remote = raw.get("remote_status") or (
        "remote" if raw.get("remote_hint") == "remote" else detect_remote(location, blob))

    smin, smax = raw.get("salary_min"), raw.get("salary_max")
    stext = raw.get("salary_text") or ""
    if smin is None:
        smin, smax, parsed_text = parse_salary(blob)
        # An annualised hourly rate must be shown as such, or the stored number
        # and the printed text disagree.
        stext = parsed_text if "annualised" in parsed_text else (stext or parsed_text)
    elif not stext or stext == "UNKNOWN":
        # A number with no text (a re-scored row): recover the text from the
        # posting, so the pay a reader sees never reads UNKNOWN beside a figure.
        p_min, _p_max, parsed_text = parse_salary(blob)
        if p_min is not None and parsed_text != "UNKNOWN":
            stext = parsed_text
        else:
            stext = f"${smin:,}" + (f" - ${smax:,}" if smax and smax != smin else "")
    if not stext:
        stext = "UNKNOWN"

    years, years_raw = parse_experience(blob)
    reds, red_w, greens, green_w = scan_flags(blob)
    # Identity warnings (e.g. a board matched by name alone) are shown to the
    # reader but carry no weight: they are not a lifestyle signal.
    life_reds = reds
    reds = reds + [x for x in (raw.get("extra_red_flags") or []) if x not in reds]
    hours = estimate_hours(title, company, blob, family, et)

    # An hourly rate annualised at 2080h overstates a part-time role by up to
    # 3x, so re-annualise against the hours the posting actually implies.
    if "annualised @2080h" in stext and hours.midpoint < 35:
        weeks = hours.midpoint * 52
        smin = int((smin or 0) / 2080 * weeks) or None
        smax = int((smax or 0) / 2080 * weeks) or None
        stext = stext.replace("annualised @2080h",
                              f"annualised at ~{hours.midpoint:.0f}h/wk")

    url = raw.get("url") or raw.get("official_job_url") or ""
    app_url = raw.get("application_url") or url
    if not valid_application_url(app_url):
        app_url = url if valid_application_url(url) else ""

    ats = raw.get("ats_provider") or "unknown"

    row = {
        "job_id": make_job_id(company, title, location, url or app_url),
        "title": title, "company": company, "location": location or "UNKNOWN",
        "remote_status": remote, "employment_type": et,
        "salary_min": smin, "salary_max": smax, "salary_text": stext,
        "estimated_hours": hours.text, "hours_confidence": hours.confidence,
        "schedule_flexibility": "; ".join(greens) or "UNKNOWN",
        "experience_required": years_raw, "education_required": clean(raw.get("education_required")) or "UNKNOWN",
        "description": desc[:12000], "responsibilities": resp[:4000], "qualifications": quals[:4000],
        "date_posted": raw.get("date_posted") or "UNKNOWN",
        "valid_through": raw.get("valid_through") or "UNKNOWN",
        "source_discovered_from": raw.get("source_discovered_from") or ats,
        "official_job_url": url, "application_url": app_url, "ats_provider": ats,
        "verification_status": raw.get("verification_status") or "UNCERTAIN",
        "verification_timestamp": raw.get("verification_timestamp") or "",
        "verification_evidence": raw.get("verification_evidence") or "",
        "film_relevance": raw.get("film_relevance") or film_rel,
        "family": family,
        "mental_drain_estimate": drain_estimate(hours, red_w, family),
        "red_flags": json.dumps(reds), "green_flags": json.dumps(greens),
        "notes": clean(raw.get("notes")),
        "content_hash": content_hash(title, company, desc[:4000]),
        "raw_snapshot": (raw.get("raw_snapshot") or desc)[:4000],
        "dedupe_key": dedupe_key(company, title, location),
        "first_seen": now(), "last_seen": now(),
        "_hours": hours, "_reds": life_reds, "_red_w": red_w, "_greens": greens, "_green_w": green_w,
        "_years": years, "_blob": blob,
        "_remote_ny_ok": remote_employable_from_ny(blob),
    }
    return row


def score_row(row: dict[str, Any]) -> dict[str, Any]:
    job = dict(row)
    job["years_required"] = row.get("_years")
    res = score_job(job, row["_hours"], row["_reds"], row["_red_w"], row["_greens"], row["_green_w"])

    # Remote roles that explicitly exclude New York are not usable.
    if row["remote_status"] == "remote" and row.get("_remote_ny_ok") is False:
        res.total = round(max(0.0, res.total - 25), 1)
        res.rationale.append("remote work appears restricted to other states (-25)")
        # The tier was set from the score before this penalty: set it again.
        res.tier = tier_for(res.total, row.get("verification_status") or "UNCERTAIN",
                            row.get("employment_type") or "unknown", row["_hours"],
                            effective_income(row.get("salary_min"), row.get("salary_max"),
                                             row["_hours"], row.get("salary_text") or ""))

    # A title scoped to another region ("Coordinator (LATAM | Remote)").
    if re.search(r"\b(latam|emea|apac|mx|brazil|india|philippines|uk|europe)\b", row.get("title") or "", re.I) \
            and not re.search(r"\b(us|usa|united states|new york|nyc)\b", row.get("title") or "", re.I):
        res.rationale.append("out of scope: the title names a region outside the US")
        res.tier = "REJECT"

    # ... or that names a city abroad after a divider ("Program Coordinator | Jerusalem").
    if re.search(r"(?:[|(,:/]|\s[-\u2013\u2014])\s*(?:jerusalem|tel aviv|israel|london|paris|berlin|madrid|barcelona|milan|rome|"
                 r"amsterdam|dublin|toronto|montreal|vancouver|mexico city|sao paulo|hong kong|singapore|tokyo|seoul|"
                 r"shanghai|beijing|mumbai|delhi|bangalore|bengaluru|sydney|melbourne|dubai|nairobi|lagos)\b",
                 row.get("title") or "", re.I) \
            and not re.search(r"\b(remote|new york|nyc)\b", row.get("title") or "", re.I) \
            and not re.search(r"\b(new york|nyc|brooklyn|manhattan|queens|bronx)\b", row.get("location") or "", re.I):
        res.rationale.append("out of scope: the title names a city outside the US")
        res.tier = "REJECT"

    # The posting describes another company than the board's owner.
    other = identity_mismatch(row.get("company") or "", row.get("description") or "")
    if other:
        flag = (f"posting describes a different company ({other}) than the board's owner: "
                "verify who the employer is before applying")
        flags = json.loads(row.get("red_flags") or "[]")
        if flag not in flags:
            row["red_flags"] = json.dumps(flags + [flag])
        res.rationale.append(flag)
        if res.tier in ("APPLY_NOW", "APPLY_GOOD_FIT", "STRETCH", "PART_TIME"):
            res.tier = "RESEARCH_ONLY"

    # A temporary job whose own stated end date has passed.
    over = temp_already_over(re.sub(r"<[^>]+>|\s+", " ", row.get("_blob") or ""), time.gmtime()[:2])
    if over:
        res.rationale.append(f"the posting says this temporary job ran through {over}")
        if res.tier in ("APPLY_NOW", "APPLY_GOOD_FIT", "STRETCH", "PART_TIME"):
            res.tier = "RESEARCH_ONLY"

    # An employer under a recorded caution (see employers.notes "CAUTION:"):
    # shown, but held at Research only until the candidate verifies it.
    if any(str(f).startswith("employer caution") for f in json.loads(row.get("red_flags") or "[]")):
        res.rationale.append("employer under caution: verify before applying")
        if res.tier in ("APPLY_NOW", "APPLY_GOOD_FIT", "STRETCH", "PART_TIME"):
            res.tier = "RESEARCH_ONLY"

    # A lead from a board that blocks automated readers (Backstage, Mandy): its
    # text and open status could not be read, so it is never ranked above Research only.
    if any(str(f).startswith("board blocks checks") for f in json.loads(row.get("red_flags") or "[]")):
        res.rationale.append("listing found through search only: open status and details unchecked")
        if res.tier in ("APPLY_NOW", "APPLY_GOOD_FIT", "STRETCH", "PART_TIME"):
            res.tier = "RESEARCH_ONLY"

    # Hard gate: the candidate is staying in New York City.
    in_scope, why_loc = location_scope(row.get("location") or "", row.get("remote_status") or "")
    if not in_scope:
        res.rationale.append(f"out of scope: {why_loc}")
        res.tier = "REJECT"

    out = dict(row)
    out["score"] = res.total
    out["acting_schedule_compatibility"] = res.acting
    out["candidate_accessibility"] = res.accessibility_label
    out["tier"] = res.tier
    out["score_breakdown"] = json.dumps(res.as_dict())
    return {k: v for k, v in out.items() if not k.startswith("_")}


# ------------------------------------------------------------------ dedupe --
_POSTING_ID = [
    re.compile(r"workable\.com/(?:[^/]+/)?j/([0-9A-Za-z]{6,})", re.I),
    re.compile(r"greenhouse\.io/(?:[^/]+/)?jobs/(\d+)|[?&]gh_jid=(\d+)", re.I),
    re.compile(r"(?:lever\.co|ashbyhq\.com)/[^/]+/([0-9a-f-]{36})", re.I),
    # Backstage: a role inside a project, else the project itself; Mandy job ids.
    re.compile(r"backstage\.com/casting/[a-z0-9-]+-\d{6,}/[a-z0-9-]+-(\d{6,})/", re.I),
    re.compile(r"backstage\.com/casting/[a-z0-9-]+-(\d{6,})/?$", re.I),
    re.compile(r"mandy\.com/.*?jobs?/.*?(\d{5,})", re.I),
]


def posting_key(url: str) -> str | None:
    """The ATS's own id for a posting, whatever form the URL takes."""
    for rx in _POSTING_ID:
        m = rx.search(url or "")
        if m:
            return next(g for g in m.groups() if g).lower()
    return None


def same_title(a: str, b: str) -> bool:
    """Do two titles name the same job, ignoring word order and small additions?"""
    wa, wb = (set(re.findall(r"[a-z0-9]+", (x or "").lower())) - {"the", "a", "of", "and", "for", "to", "in", "at"}
              for x in (a, b))
    return bool(wa and wb) and len(wa & wb) / len(wa | wb) >= 0.7


def find_duplicate(conn: sqlite3.Connection, row: dict[str, Any]) -> str | None:
    key = posting_key(row.get("application_url") or row.get("official_job_url") or "")
    if key:
        for other in conn.execute("SELECT job_id, application_url, official_job_url FROM jobs "
                                  "WHERE job_id<>? AND (application_url LIKE ? OR official_job_url LIKE ?)",
                                  (row["job_id"], f"%{key}%", f"%{key}%")):
            if key in (posting_key(other["application_url"] or "") or "",
                       posting_key(other["official_job_url"] or "") or ""):
                return other["job_id"]
    # Without a known employer, title + place says nothing: two different
    # "Production Assistant" gigs on one board are two postings.
    if key and (row.get("company") or "UNKNOWN") == "UNKNOWN":
        return None
    cur = conn.execute("SELECT job_id, application_url, official_job_url, description, ats_provider "
                       "FROM jobs WHERE dedupe_key=?", (row["dedupe_key"],))
    for other in cur.fetchall():
        if other["job_id"] != row["job_id"]:
            return other["job_id"]
    # URL identity
    for col in ("application_url", "official_job_url"):
        if row.get(col):
            r = conn.execute(f"SELECT job_id FROM jobs WHERE {col}=? AND job_id<>?",
                             (row[col], row["job_id"])).fetchone()
            if r:
                return r["job_id"]
    # Description similarity within the same company. The titles must agree too:
    # an employer's postings share so much standard text that a box-office job
    # and an HR job can look alike.
    if len(row.get("description") or "") > 600:
        cur = conn.execute("SELECT job_id, title, description FROM jobs WHERE company=? AND job_id<>?",
                           (row["company"], row["job_id"]))
        for other in cur.fetchall():
            if not other["description"] or not same_title(row["title"], other["title"]):
                continue
            ratio = difflib.SequenceMatcher(
                None, row["description"][:2500], other["description"][:2500]).quick_ratio()
            if ratio > 0.93:
                return other["job_id"]
    return None


def better_url(a: dict, b: sqlite3.Row) -> bool:
    """Is `a` (new) a better canonical source than `b` (stored)?"""
    return URL_RANK.get(a.get("ats_provider", "unknown"), 1) > URL_RANK.get(b["ats_provider"] or "unknown", 1)


def store(conn: sqlite3.Connection, raw: dict[str, Any]) -> tuple[str, str]:
    """Normalise, score, dedupe and persist. Returns (job_id, action)."""
    row = build_row(raw)
    # The same posting read again: refresh its text, but keep when it was first
    # found and what the last live check said. A job marked dead that is listed
    # again goes back to unchecked.
    known = conn.execute("SELECT * FROM jobs WHERE job_id=?", (row["job_id"],)).fetchone()
    if known:
        if len(row.get("description") or "") < 200 < len(known["description"] or ""):
            row = build_row({**raw, "description": known["description"]})
        row["first_seen"] = known["first_seen"] or row["first_seen"]
        row["notes"] = known["notes"] or row.get("notes")
        if raw.get("verification_status"):
            pass                      # this source brings its own check
        elif known["verification_status"] and known["verification_status"] != "DEAD":
            for col in ("verification_status", "verification_timestamp", "verification_evidence"):
                row[col] = known[col]
        elif known["verification_status"] == "DEAD":
            row["verification_timestamp"] = row["verification_evidence"] = ""
    row = score_row(row)
    if not row["title"] or not row["company"]:
        return "", "skipped_incomplete"

    dup = find_duplicate(conn, row)
    if dup:
        stored = conn.execute("SELECT * FROM jobs WHERE job_id=?", (dup,)).fetchone()
        if better_url(row, stored):
            merged = dict(row)
            merged["job_id"] = dup
            merged["first_seen"] = stored["first_seen"]
            merged["notes"] = clean((stored["notes"] or "") + " | merged duplicate")
            upsert(conn, "jobs", merged, "job_id")
            conn.commit()
            return dup, "merged_upgraded"
        conn.execute("UPDATE jobs SET last_seen=? WHERE job_id=?", (now(), dup))
        conn.commit()
        return dup, "duplicate"

    upsert(conn, "jobs", row, "job_id")
    conn.commit()
    return row["job_id"], "seen_again" if known else "inserted"


# --------------------------------------------------------- title learning --
GENERIC_WORDS = re.compile(r"\b(?:i{1,3}|senior|junior|jr|sr|nyc|new york|remote|hybrid|"
                           r"full[- ]time|part[- ]time|temp|contract|\d{4})\b", re.I)


def learn_titles(conn: sqlite3.Connection, min_score: float = 62.0) -> list[str]:
    """Feed unexpected but high-scoring titles back into the taxonomy."""
    known = set()
    for fam in FAMILIES.values():
        known.update(fam["titles"])
    known.update(load_learned_titles())

    new: list[str] = []
    for r in conn.execute("SELECT title FROM jobs WHERE score >= ?", (min_score,)):
        t = GENERIC_WORDS.sub(" ", (r["title"] or "").lower())
        t = re.sub(r"[^a-z ]+", " ", t)
        t = re.sub(r"\s+", " ", t).strip()
        if not t or len(t) < 6:
            continue
        if any(k in t for k in known):
            continue
        new.append(t)
    if new:
        save_learned_titles(load_learned_titles() + new)
    return sorted(set(new))


# ----------------------------------------------------------------- rescore --
_RESCORED = ("score", "tier", "acting_schedule_compatibility", "candidate_accessibility",
             "score_breakdown", "family", "estimated_hours", "hours_confidence",
             "mental_drain_estimate", "red_flags", "green_flags", "salary_min", "salary_max",
             "salary_text", "employment_type", "remote_status", "schedule_flexibility")


def rescore_all(conn: sqlite3.Connection) -> dict[str, int]:
    """Re-run normalisation and scoring over every stored row.

    Used when the scoring model changes: discovery and verification results
    (URLs, timestamps, live status, first_seen) are kept; only the derived
    fields are recomputed."""
    changed = 0
    tiers: dict[str, int] = {}
    for r in conn.execute("SELECT * FROM jobs").fetchall():
        reds = json.loads(r["red_flags"] or "[]")
        raw = {k: r[k] for k in r.keys()}
        raw.update({
            "url": r["official_job_url"], "employment_type_raw": r["employment_type"],
            "salary_text": "" if (r["salary_text"] or "") == "UNKNOWN" else r["salary_text"],
            "extra_red_flags": [x for x in reds if x.startswith(("employer identity unconfirmed", "employer caution", "board blocks checks"))],
        })
        new = score_row(build_row(raw))
        if new["score"] != r["score"] or new["tier"] != r["tier"]:
            changed += 1
        conn.execute(f"UPDATE jobs SET {', '.join(c + '=?' for c in _RESCORED)} WHERE job_id=?",
                     [new.get(c) for c in _RESCORED] + [r["job_id"]])
        tiers[new["tier"]] = tiers.get(new["tier"], 0) + 1
    conn.commit()
    return {"rows": sum(tiers.values()), "changed": changed, **tiers}


def dedupe_all(conn: sqlite3.Connection) -> int:
    """Remove stored rows that are the same ATS posting as an older row."""
    seen: dict[str, str] = {}
    removed = 0
    for r in conn.execute("SELECT job_id, application_url, official_job_url FROM jobs "
                          "ORDER BY first_seen, job_id").fetchall():
        key = posting_key(r["application_url"] or "") or posting_key(r["official_job_url"] or "")
        if not key:
            continue
        if key in seen:
            conn.execute("DELETE FROM jobs WHERE job_id=?", (r["job_id"],))
            removed += 1
        else:
            seen[key] = r["job_id"]
    conn.commit()
    return removed
