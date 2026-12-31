"""Resolve an employer's public ATS board without touching its own website.

The crawler's normal route to a board is the employer's domain: fetch the
homepage, follow the careers link, detect the ATS. That route needs outbound
access to several hundred arbitrary domains, which a locked-down network
cannot give. The brief's fallback is "try its public ATS page", and every
major ATS exposes an unauthenticated board endpoint keyed by a short slug
derived from the company name, so the slug can be probed directly.

Guard against false matches. A guessed slug that happens to exist belongs to
*someone*, not necessarily to this employer. A probe is only accepted when:

  * the provider reports the board's company name and it matches, or
  * the provider reports no name, but the slug is an exact rendering of the
    employer's full name (not a truncation or a single word of it).

Every probe is logged so a later run does not repeat it.
"""

from __future__ import annotations

import json
import re
import sqlite3

from .db import now, record_search, seen_query, upsert
from .fetch import Fetcher
from .normalize import norm_company

_ALNUM = re.compile(r"[^a-z0-9]+")
_SUFFIX = re.compile(r"\b(inc|llc|ltd|lp|plc|corp|corporation|co|company|holdings|"
                     r"group|international|worldwide)\b")


def candidate_slugs(name: str) -> list[str]:
    """Slug renderings of the *whole* employer name, most likely first."""
    n = (name or "").lower().strip()
    if not n:
        return []
    n = n.replace("&", " and ").replace("+", " plus ")
    n = _ALNUM.sub(" ", n).strip()
    bare = _SUFFIX.sub(" ", n).strip()
    bare = re.sub(r"\s+", " ", bare)
    no_the = re.sub(r"^the ", "", bare).strip()

    out: list[str] = []
    for base in (no_the, bare, n):
        base = re.sub(r"\s+", " ", base).strip()
        if not base:
            continue
        for s in (base.replace(" ", ""), base.replace(" ", "-")):
            if len(s) >= 3 and s not in out:
                out.append(s)
    return out[:4]


_LEGAL = {"inc", "llc", "ltd", "lp", "plc", "corp", "corporation", "co", "company",
          "the", "holdings", "group", "and"}
# Words a company may or may not carry in its ATS display name. Only these may
# differ between the two names; any other extra word means a different company.
_GENERIC = {"entertainment", "studios", "studio", "media", "films", "film", "pictures",
            "productions", "production", "networks", "network", "ai", "ml", "labs", "lab",
            "inc", "hq", "us", "usa", "nyc", "global", "digital", "creative", "agency",
            "worldwide", "international", "co"}


def _tokens(name: str) -> set[str]:
    n = (name or "").lower().replace("&", " and ")
    return {t for t in re.findall(r"[a-z0-9]+", n) if t not in _LEGAL}


def _name_matches(employer: str, board_name: str) -> bool:
    """Same company, allowing only generic words ("Films", "AI") to differ.

    Deliberately strict: "Imagine Entertainment" must not match "Imagine
    Learning", even though both reduce to "imagine" once industry words go."""
    a, b = _tokens(employer), _tokens(board_name)
    if not a or not b:
        return False
    if a == b:
        return True
    core_a, core_b = a - _GENERIC, b - _GENERIC
    if not core_a or not core_b:
        return False
    return core_a == core_b and (a ^ b) <= _GENERIC


def _ambiguous(employer: str) -> bool:
    """A one-word, letters-only, short name ("Neon", "Runway") is often shared by
    unrelated companies, so a board found under it may belong to someone else.
    Names with digits or longer coined words ("A24", "Netflix") rarely collide."""
    toks = norm_company(employer).split()
    return len(toks) == 1 and toks[0].isalpha() and len(toks[0]) <= 6


def _exact_rendering(employer: str, slug: str) -> bool:
    """True when the slug is the whole name, not a guess at part of it."""
    return slug in candidate_slugs(employer)[:2]


# Each prober returns (hit, board_name_or_None, job_count). `hit` means the
# board exists; the caller decides whether it belongs to this employer.

def _greenhouse(slug: str, f: Fetcher):
    r = f.get(f"https://boards-api.greenhouse.io/v1/boards/{slug}", retries=0, json_expected=True)
    if not r.ok:
        return False, None, 0
    try:
        return True, (json.loads(r.text) or {}).get("name"), -1
    except Exception:
        return False, None, 0


def _workable(slug: str, f: Fetcher):
    r = f.get(f"https://apply.workable.com/api/v1/widget/accounts/{slug}?details=true",
              retries=0, json_expected=True)
    if not r.ok:
        return False, None, 0
    try:
        d = json.loads(r.text) or {}
    except Exception:
        return False, None, 0
    return True, d.get("name"), len(d.get("jobs") or [])


def _lever(slug: str, f: Fetcher):
    r = f.get(f"https://api.lever.co/v0/postings/{slug}?mode=json", retries=0, json_expected=True)
    if not r.ok:
        return False, None, 0
    try:
        d = json.loads(r.text)
    except Exception:
        return False, None, 0
    return isinstance(d, list), None, len(d) if isinstance(d, list) else 0


def _smartrecruiters(slug: str, f: Fetcher):
    r = f.get(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=1",
              retries=0, json_expected=True)
    if not r.ok:
        return False, None, 0
    try:
        d = json.loads(r.text) or {}
    except Exception:
        return False, None, 0
    if "totalFound" not in d:
        return False, None, 0
    return True, None, int(d.get("totalFound") or 0)


def _ashby(slug: str, f: Fetcher):
    r = f.get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}", retries=0, json_expected=True)
    if not r.ok:
        return False, None, 0
    try:
        d = json.loads(r.text) or {}
    except Exception:
        return False, None, 0
    if "jobs" not in d:
        return False, None, 0
    return True, None, len(d.get("jobs") or [])


def _recruitee(slug: str, f: Fetcher):
    r = f.get(f"https://{slug}.recruitee.com/api/offers/", retries=0, json_expected=True)
    if not r.ok:
        return False, None, 0
    try:
        d = json.loads(r.text) or {}
    except Exception:
        return False, None, 0
    if "offers" not in d:
        return False, None, 0
    return True, None, len(d.get("offers") or [])


# Ordered by how often these boards turn up among media/entertainment employers,
# and by how cheap the probe is. Greenhouse and Workable come first because they
# name the board's owner, which is the only strong guard available.
PROBERS = [
    ("greenhouse", _greenhouse),
    ("workable", _workable),
    ("lever", _lever),
    # SmartRecruiters is omitted: api.smartrecruiters.com/robots.txt disallows
    # every crawler except LinkedIn's, so it is not probed at all.
    ("ashby", _ashby),
]

NAMED_PROVIDERS = {"greenhouse", "workable"}


RETRY_DAYS = 14     # a board that didn't exist may open later: guess again after this


def _recent(conn: sqlite3.Connection, query: str) -> bool:
    """True if this exact probe ran within RETRY_DAYS."""
    import datetime as dt
    row = conn.execute("SELECT executed_at FROM searches WHERE channel='slug_probe' AND query=?",
                       (query,)).fetchone()
    if not row or not row["executed_at"]:
        return False
    try:
        when = dt.datetime.fromisoformat(row["executed_at"].replace("Z", "+00:00"))
    except ValueError:
        return False
    return (dt.datetime.now(dt.timezone.utc) - when).days < RETRY_DAYS


def _ask(fn, slug: str, f: Fetcher) -> tuple:
    try:
        return fn(slug, f)
    except Exception:  # noqa: BLE001 - an odd answer is a miss, not a crash
        return False, None, 0


def _prefetch(conn: sqlite3.Connection, names: list[str], f: Fetcher) -> dict[str, tuple]:
    """Ask the providers about these employers at the same time, one thread each.

    Each provider is a separate host with its own delay between requests, so no
    host is asked any faster than before; only the waiting overlaps."""
    from concurrent.futures import ThreadPoolExecutor
    slugs = list(dict.fromkeys(s for n in names for s in candidate_slugs(n)))
    todo = {p: [s for s in slugs if not _recent(conn, f"{p}:{s}")] for p, _ in PROBERS}

    def one(item):
        provider, fn = item
        return {f"{provider}:{s}": _ask(fn, s, f) for s in todo[provider]}

    out: dict[str, tuple] = {}
    with ThreadPoolExecutor(len(PROBERS)) as pool:
        for part in pool.map(one, PROBERS):
            out.update(part)
    return out


def probe_employer(conn: sqlite3.Connection, employer_id: str, name: str,
                   f: Fetcher, iteration: int = 0,
                   answers: dict[str, tuple] | None = None) -> tuple[str, str] | None:
    """Find (provider, slug) for one employer, or None. Logs every probe."""
    slugs = candidate_slugs(name)
    if not slugs:
        return None

    for provider, fn in PROBERS:
        for slug in slugs:
            q = f"{provider}:{slug}"
            if _recent(conn, q):
                continue
            hit, board_name, count = (answers or {}).get(q) or _ask(fn, slug, f)
            record_search(conn, iteration, "slug_probe", q, 1 if hit else 0, 0,
                          f"employer={name}; board_name={board_name or ''}; jobs={count}")

            if not hit:
                continue
            if board_name:
                accepted = _name_matches(name, board_name)
            elif provider in NAMED_PROVIDERS:
                accepted = False          # named provider gave no name: unverifiable
            else:
                accepted = _exact_rendering(name, slug) and count > 0
            if accepted:
                return provider, slug
    return None


def probe_all(conn: sqlite3.Connection, f: Fetcher, limit: int = 400,
              verbose: bool = True, iteration: int = 0) -> dict[str, int]:
    """Probe every employer that has no board yet."""
    # Never-probed employers first, then misses old enough to retry.
    candidates = conn.execute(
        "select employer_id, name, notes from employers "
        "where (ats_provider is null or ats_provider in ('', 'company_site')) "
        "order by (coalesce(notes, '') like 'slug probe:%'), priority desc, name").fetchall()
    rows = []
    for r in candidates:
        if (r["notes"] or "").startswith("slug probe:"):
            slugs = candidate_slugs(r["name"])
            if not slugs or _recent(conn, f"greenhouse:{slugs[0]}"):
                continue
        rows.append(r)
        if len(rows) >= limit:
            break
    found = 0
    answers: dict[str, tuple] = {}
    for i, row in enumerate(rows):
        if i % 25 == 0:          # in batches, so an interrupted run loses little
            answers = _prefetch(conn, [r["name"] for r in rows[i:i + 25]], f)
            if i:
                print(f"  board probe: {i} of {len(rows)} employers, {found} boards found", flush=True)
        hit = probe_employer(conn, row["employer_id"], row["name"], f, iteration, answers)
        if hit:
            provider, slug = hit
            from .ats import BY_NAME
            upsert(conn, "employers", {
                "employer_id": row["employer_id"],
                "ats_provider": provider, "ats_slug": slug,
                "ats_url": BY_NAME[provider].board_url(slug),
                "check_status": "board_found", "last_checked": now(),
                "notes": (f"board found by slug probe ({provider}:{slug})"
                          + ("; AMBIGUOUS single-word name, employer identity unconfirmed"
                             if _ambiguous(row["name"]) else "")),
            }, "employer_id")
            found += 1
            if verbose:
                print(f"  board: {row['name']} -> {provider}:{slug}", flush=True)
        else:
            # Remember the miss so the next iteration spends its budget elsewhere.
            conn.execute("UPDATE employers SET notes=? WHERE employer_id=?",
                         (f"slug probe: no public board found ({now()[:10]}) under "
                          + ", ".join(candidate_slugs(row["name"])), row["employer_id"]))
        conn.commit()
    return {"probed": len(rows), "boards_found": found}
