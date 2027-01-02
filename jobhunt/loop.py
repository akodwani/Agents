"""The discovery -> crawl -> extract -> verify -> score -> dedupe -> expand loop.

Runs until marginal discovery plateaus, not until the first batch is produced.
"""

from __future__ import annotations

import json
import re
import sqlite3
import time
from dataclasses import dataclass, field

from .ats import RateLimited, BY_NAME, detect_ats, list_jobs as ats_list_jobs
from .config.employers_seed import PEERS, SEED
from .config.taxonomy import EMPLOYER_INDUSTRIES, FAMILIES, all_titles, load_learned_titles
from .db import connect, enqueue, mark, now, record_search, record_source, upsert
from .discover import find_careers_url, resolve_ats, scrape_careers_page, sitemap_job_urls
from .fetch import Fetcher
from .normalize import content_hash, norm_company
from .pipeline import build_row, learn_titles, score_row, store
from .verify import verify

NYC_RE = re.compile(r"\bnew york\b|\bnyc\b|\bbrooklyn\b|\bqueens\b|\bmanhattan\b|\bny\b|"
                    r"\bremote\b|\banywhere\b|\bus\b|\bunited states\b|\bhybrid\b", re.I)
OTHER_METRO_RE = re.compile(
    r"\b(los angeles|burbank|culver city|santa monica|atlanta|chicago|austin|london|"
    r"toronto|vancouver|dublin|paris|berlin|mumbai|bangalore|seattle|san francisco|"
    r"boston|miami|dallas|denver|nashville|philadelphia|washington|d\.c\.)\b", re.I)


def employer_id(name: str) -> str:
    return content_hash(norm_company(name))[:16]


def seed_employers(conn: sqlite3.Connection) -> int:
    added = 0
    for name, industry, website, why in SEED:
        eid = employer_id(name)
        if conn.execute("SELECT 1 FROM employers WHERE employer_id=?", (eid,)).fetchone():
            continue
        upsert(conn, "employers", {
            "employer_id": eid, "name": name, "industry": industry,
            "website": f"https://{website}" if website else "",
            "why_relevant": why, "discovered_from": "seed",
            "nyc_presence": 1 if "nyc" in why.lower() or "new york" in why.lower() else 0,
            "priority": 0.8 if any(k in industry for k in ("film", "production", "ai", "television", "streaming")) else 0.6,
        }, "employer_id")
        added += 1
    for peer_of, industry, names in PEERS:
        for name in names:
            if add_employer(conn, name, industry, why=f"peer of {peer_of}, one of the best-matching employers",
                            source=f"peer of {peer_of}"):
                added += 1
    conn.commit()
    return added


def add_employer(conn: sqlite3.Connection, name: str, industry: str = "unknown",
                 website: str = "", why: str = "", source: str = "expansion",
                 careers_url: str = "", ats_provider: str = "", ats_slug: str = "") -> bool:
    if not name or len(name) < 2:
        return False
    eid = employer_id(name)
    existing = conn.execute("SELECT 1 FROM employers WHERE employer_id=?", (eid,)).fetchone()
    row = {"employer_id": eid, "name": name, "industry": industry,
           "website": website, "why_relevant": why, "discovered_from": source}
    if careers_url:
        row["careers_url"] = careers_url
    if ats_provider:
        row["ats_provider"] = ats_provider
        row["ats_slug"] = ats_slug
        row["ats_url"] = BY_NAME[ats_provider].board_url(ats_slug) if ats_provider in BY_NAME else ""
    upsert(conn, "employers", row, "employer_id")
    conn.commit()
    return existing is None


# ------------------------------------------------------------- relevance ---
def location_ok(location: str, remote_hint: str = "") -> bool:
    loc = (location or "").strip()
    if not loc:
        return True                       # unknown location: keep, resolve later
    if remote_hint == "remote":
        return True
    if OTHER_METRO_RE.search(loc) and not NYC_RE.search(loc):
        return False
    return bool(NYC_RE.search(loc)) or len(loc) < 3


TITLE_HINTS = None


def title_relevant(title: str) -> bool:
    global TITLE_HINTS
    if TITLE_HINTS is None:
        TITLE_HINTS = set(all_titles())
    t = (title or "").lower()
    if not t:
        return True                       # stub without a title: fetch detail first
    if any(h in t for h in TITLE_HINTS):
        return True
    generic = ("coordinator", "associate", "assistant", "researcher", "research",
               "writer", "producer", "development", "production", "content",
               "editorial", "creative", "programming", "archivist", "curator",
               "specialist", "analyst", "operations",
               # the candidate's two tracks (2026-12-17)
               "casting", "talent", "booker", "booking", "model", "showroom", "sample", "stylist",
               "styling", "wardrobe", "studio", "concierge", "receptionist", "front desk", "front of house", "house manager", "usher",
               "library", "admissions", "enrollment", "membership", "proctor", "leasing", "attendant",
               "visitor", "guest", "walker", "scheduler")
    return any(g in t for g in generic)


def prefilter(stub: dict) -> bool:
    return title_relevant(stub.get("title", "")) and location_ok(
        stub.get("location", ""), stub.get("remote_hint", ""))


# ------------------------------------------------------------- iteration ---
@dataclass
class IterationStats:
    iteration: int
    candidates: int = 0
    verified: int = 0
    admitted: int = 0
    rejected: int = 0
    duplicates: int = 0
    new_titles: list[str] = field(default_factory=list)
    new_employers: list[str] = field(default_factory=list)
    blocked_domains: list[str] = field(default_factory=list)
    expansion_reason: str = ""
    notes: list[str] = field(default_factory=list)


# Board services whose hosts are allowed for every employer; others (JazzHR,
# Rippling, ...) sit on per-company hosts that need approval first.
OPEN_BOARD_PROVIDERS = {"greenhouse", "lever", "ashby", "workable", "recruitee", "smartrecruiters", "workday"}


def _queue_board_host(conn: sqlite3.Connection, employer: str, url: str) -> None:
    from urllib.parse import urlparse
    host = urlparse(url).netloc.lower()
    conn.execute("CREATE TABLE IF NOT EXISTS career_sites (host TEXT PRIMARY KEY, employer TEXT, url TEXT, "
                 "status TEXT, found_at TEXT, requested_at TEXT, checked_at TEXT, note TEXT)")
    conn.execute("INSERT OR IGNORE INTO career_sites (host, employer, url, status, found_at, note) "
                 "VALUES (?,?,?,?,?,?)", (host, employer, url, "needs_access", now(),
                                          "job board linked from the employer's careers page"))


def crawl_employer(conn: sqlite3.Connection, emp: sqlite3.Row, f: Fetcher,
                   stats: IterationStats, verify_top: int = 12) -> None:
    """Resolve one employer's board and ingest whatever it currently lists."""
    eid = emp["employer_id"]
    careers = emp["careers_url"]
    provider, slug = emp["ats_provider"], emp["ats_slug"]
    status = "ok"

    if not provider:
        if not careers and emp["website"]:
            careers, st = find_careers_url(emp["website"], f)
            if st != "ok":
                status = st
        if careers:
            provider, slug, board = resolve_ats(careers, f)
            if provider in BY_NAME and slug and provider not in OPEN_BOARD_PROVIDERS:
                _queue_board_host(conn, emp["name"], BY_NAME[provider].board_url(slug))
        else:
            provider = slug = None

    stubs: list[dict] = []
    if provider and slug:
        try:
            stubs = ats_list_jobs(provider, slug, f)
        except RateLimited:
            # Not read, so not "checked": it stays due, and the next run tries it first.
            conn.execute("UPDATE employers SET ats_provider=?, ats_slug=?, check_status='rate_limited', "
                         "last_checked=NULL WHERE employer_id=?", (provider, slug, eid))
            conn.commit()
            stats.blocked_domains.append(f"{provider}:rate_limited")
            return
        except Exception as exc:                     # noqa: BLE001 - adapter robustness
            status = "error"
            stats.blocked_domains.append(f"{provider}:{exc.__class__.__name__}")
    elif careers:
        stubs = scrape_careers_page(careers, f)
        provider = provider or "company_site"
    elif emp["website"]:
        for url in sitemap_job_urls(emp["website"], f, limit=80):
            stubs.append({"url": url, "application_url": url, "title": "",
                          "ats_provider": "company_site", "needs_detail": True})
        status = "ok" if stubs else (status if status != "ok" else "unresolved")

    upsert(conn, "employers", {
        "employer_id": eid, "careers_url": careers or "", "ats_provider": provider or "",
        "ats_slug": slug or "", "ats_url": (BY_NAME[provider].board_url(slug)
                                            if provider in BY_NAME and slug else ""),
        "last_checked": now(), "check_status": status,
        "total_jobs_seen": len(stubs),
    }, "employer_id")

    # Company-site links carry no title or text yet: open each posting first.
    if any(s.get("needs_detail") for s in stubs):
        from .discover import fill_detail
        filled = []
        for s_ in stubs[:60]:
            s_.setdefault("company", emp["name"])
            d = fill_detail(s_, f) if s_.get("needs_detail") else s_
            if d:
                d.setdefault("company", emp["name"])
                filled.append(d)
        stubs = filled
    kept = [s for s in stubs if prefilter(s)]
    stats.candidates += len(stubs)

    matching = 0
    for stub in kept[:80]:
        stub.setdefault("company", emp["name"])
        stub["company"] = stub.get("company") or emp["name"]
        stub["source_discovered_from"] = f"employer_crawl:{emp['name']}"
        # A one-word board match is confirmed when the posting itself names the employer.
        if "AMBIGUOUS" in (emp["notes"] or "") and \
                emp["name"].lower() not in (stub.get("description") or "").lower():
            stub["extra_red_flags"] = ["employer identity unconfirmed: board matched by a single-word company name - check this is the right company"]
        if "CAUTION:" in (emp["notes"] or ""):
            reason = (emp["notes"] or "").split("CAUTION:", 1)[1].strip()
            stub["extra_red_flags"] = (stub.get("extra_red_flags") or []) + [f"employer caution: {reason}"]
        row = score_row(build_row(stub))
        if row["score"] < 45:
            stats.rejected += 1
            continue
        job_id, action = store(conn, stub)
        if action == "inserted":
            matching += 1
            stats.admitted += 1
        elif action == "seen_again":
            matching += 1
        elif action in {"duplicate", "merged_upgraded"}:
            stats.duplicates += 1

    conn.execute("UPDATE employers SET matching_jobs=? WHERE employer_id=?", (matching, eid))
    # A board that has never produced a job worth showing is crawled less often
    # (see DORMANT_AFTER): count consecutive crawls that left it with none.
    if provider and slug:
        useful = conn.execute("SELECT 1 FROM jobs WHERE company=? AND tier<>'REJECT' "
                              "AND verification_status<>'DEAD' LIMIT 1", (emp["name"],)).fetchone()
        conn.execute("UPDATE employers SET empty_crawls=?, last_crawled=? WHERE employer_id=?",
                     (0 if useful else (emp["empty_crawls"] or 0) + 1, now(), eid))
    conn.commit()


# Job boards that answer automated readers with a CAPTCHA (checked 2026-12-21).
# Their listings come in only as search-index leads; nothing here requests them.
BLOCKING_BOARDS = {"backstage", "mandy"}


def verify_pending(conn: sqlite3.Connection, f: Fetcher, stats: IterationStats,
                   limit: int = 60, min_score: float = 55.0, recheck_hours: float = 24.0) -> None:
    """Verify unverified rows, and re-verify live ones whose verdict has aged:
    a job confirmed open last week may have closed since."""
    cutoff = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - recheck_hours * 3600))
    # Every verdict ages the same way, an unclear one included: re-testing the
    # same unclear rows each round would use up the limit before the rows that
    # were never checked are reached. Those come first.
    rows = conn.execute(
        "SELECT * FROM jobs WHERE score >= ? AND COALESCE(tier,'') <> 'REJECT' "
        "AND COALESCE(verification_status,'') IN ('UNCERTAIN','','LIVE_CONFIRMED','LIKELY_LIVE') "
        "AND COALESCE(verification_timestamp,'') <= ? "
        "ORDER BY (COALESCE(verification_timestamp,'')='') DESC, score DESC", (min_score, cutoff)).fetchall()
    # Boards that answer with a CAPTCHA wall are never knocked on.
    rows = [r for r in rows if (r["ats_provider"] or "") not in BLOCKING_BOARDS][:limit]
    for r in rows:
        url = r["application_url"] or r["official_job_url"]
        # A job read from the employer's own Greenhouse board can be checked there
        # even when its link opens on the company's site.
        board = ""
        if r["ats_provider"] == "greenhouse" and (r["source_discovered_from"] or "").startswith("employer_crawl:"):
            e = conn.execute("SELECT ats_slug FROM employers WHERE ats_provider='greenhouse' AND name=?",
                             (r["source_discovered_from"].split(":", 1)[1],)).fetchone()
            board = (e["ats_slug"] or "") if e else ""
        res = verify(url, r["title"], r["company"], f, gh_board=board)
        conn.execute(
            "UPDATE jobs SET verification_status=?, verification_timestamp=?, verification_evidence=? "
            "WHERE job_id=?",
            (res["verification_status"], res["verification_timestamp"],
             res["verification_evidence"], r["job_id"]))
        stats.verified += 1
        if res["verification_status"] == "DEAD":
            conn.execute("UPDATE jobs SET tier='REJECT' WHERE job_id=?", (r["job_id"],))
            stats.rejected += 1
        if stats.verified % 25 == 0:      # saved as it goes, so a long check shows it is moving
            conn.commit()
            print(f"  live check: {stats.verified} of {len(rows)} jobs, {stats.rejected} closed", flush=True)
    conn.commit()


_BOARD_LINK = re.compile(
    r"https?://(?:job-boards|boards)\.greenhouse\.io/[A-Za-z0-9_-]+|"
    r"https?://jobs\.lever\.co/[A-Za-z0-9_.-]+|"
    r"https?://jobs\.ashbyhq\.com/[A-Za-z0-9_.%-]+|"
    r"https?://apply\.workable\.com/[A-Za-z0-9_-]+", re.I)


def _board_name(provider: str, slug: str, f: Fetcher | None) -> str | None:
    """The board's own company name, where the ATS reports one; None if it doesn't exist."""
    from .slugprobe import _greenhouse, _workable, _lever, _ashby
    fn = {"greenhouse": _greenhouse, "workable": _workable, "lever": _lever, "ashby": _ashby}.get(provider)
    if fn is None or f is None:
        return None
    try:
        hit, name, count = fn(slug, f)
    except Exception:
        return None
    if not hit:
        return None
    return name or slug.replace("-", " ").replace("_", " ").title()


# Website menu text run together ("Events Academic Partners Media") is not a company.
_MENU_WORDS = re.compile(r"\b(?:Events|Partners|Resources|Roundtables|Donate|Careers|Programs|About|Contact|"
                         r"Newsletter|Volunteer|Press|Locations|Reports|Social)\b")


def expand_employers_from_jobs(conn: sqlite3.Connection, stats: IterationStats,
                               f: Fetcher | None = None) -> None:
    """Grow the employer list from what the stored postings point at.

    1. A posting whose application link is on an ATS gives its employer that
       board, if the employer has none yet.
    2. Job-board links inside posting text (partner studios, sister brands,
       agencies) become new employers, once the board is confirmed to exist.
    3. Names like "X Studios" in high-scoring postings become candidates for
       the board probe."""
    watched = {(r["ats_provider"], (r["ats_slug"] or "").lower())
               for r in conn.execute("SELECT ats_provider, ats_slug FROM employers")}

    for r in conn.execute("SELECT company, application_url FROM jobs").fetchall():
        provider, slug = detect_ats(r["application_url"] or "")
        if provider and slug and (provider, slug.lower()) not in watched:
            cur = conn.execute(
                "UPDATE employers SET ats_provider=?, ats_slug=? WHERE name=? "
                "AND COALESCE(ats_provider,'') IN ('', 'company_site')",
                (provider, slug, r["company"]))
            if cur.rowcount:
                watched.add((provider, slug.lower()))

    links: set[tuple[str, str]] = set()
    for r in conn.execute("SELECT description FROM jobs WHERE score >= 45").fetchall():
        for url in _BOARD_LINK.findall(r["description"] or ""):
            provider, slug = detect_ats(url)
            if provider and slug and (provider, slug.lower()) not in watched:
                links.add((provider, slug))
    for provider, slug in sorted(links)[:40]:
        name = _board_name(provider, slug, f)
        if name and add_employer(conn, name, industry="linked from a posting",
                                 why="its job board is linked from a stored posting",
                                 source="board_link_in_posting",
                                 ats_provider=provider, ats_slug=slug):
            stats.new_employers.append(name)
            watched.add((provider, slug.lower()))

    company_re = re.compile(r"\b([A-Z][A-Za-z0-9&'.-]+(?:\s+[A-Z][A-Za-z0-9&'.-]+){0,3})\s+"
                            r"(?:Studios|Pictures|Productions|Media|Entertainment|Films|Post|VFX)\b")
    for r in conn.execute("SELECT description FROM jobs WHERE score >= 55").fetchall():
        for m in company_re.finditer(r["description"] or ""):
            name = m.group(0).strip()
            if _MENU_WORDS.search(name):
                continue
            if 4 < len(name) < 60 and add_employer(
                    conn, name, industry="mentioned in posting",
                    why="named in a high-scoring job description", source="description_mining"):
                stats.new_employers.append(name)
    conn.commit()


def plateaued(history: list[IterationStats], window: int = 3, threshold: int = 3) -> bool:
    if len(history) < window:
        return False
    return all(h.admitted <= threshold for h in history[-window:])


def self_critique(conn: sqlite3.Connection, stats: IterationStats) -> str:
    """Answers the ten loop questions from the brief, from live database state."""
    fam_counts = {r["family"]: r["c"] for r in conn.execute(
        "SELECT family, COUNT(*) c FROM jobs WHERE tier<>'REJECT' GROUP BY family")}
    under = [f for f in FAMILIES if fam_counts.get(f, 0) < 3]
    unchecked = conn.execute(
        "SELECT COUNT(*) c FROM employers WHERE last_checked IS NULL").fetchone()["c"]
    blocked = [r["domain"] for r in conn.execute(
        "SELECT domain FROM sources WHERE status LIKE 'blocked%' LIMIT 25")]
    analytics = conn.execute(
        "SELECT COUNT(*) c FROM jobs WHERE tier<>'REJECT' AND family='freedom_professional' "
        "AND (title LIKE '%analyst%' OR title LIKE '%operations%')").fetchone()["c"]
    total = conn.execute("SELECT COUNT(*) c FROM jobs WHERE tier<>'REJECT'").fetchone()["c"]
    dead = conn.execute("SELECT COUNT(*) c FROM jobs WHERE verification_status='DEAD'").fetchone()["c"]
    unverified = conn.execute(
        "SELECT COUNT(*) c FROM jobs WHERE verification_status='UNCERTAIN' AND score>=55").fetchone()["c"]
    top_film = conn.execute(
        "SELECT AVG(score) s FROM jobs WHERE family IN ('entertainment_development','physical_production')"
    ).fetchone()["s"] or 0
    top_free = conn.execute(
        "SELECT AVG(score) s FROM jobs WHERE family='freedom_professional'").fetchone()["s"] or 0

    return "\n".join([
        f"1. Underrepresented families: {', '.join(under) if under else 'none - all families have >=3 admitted jobs'}.",
        f"2. Source types not yet exhausted: {unchecked} employers in the database have never been crawled.",
        f"3. Companies not yet crawled: {unchecked} (see companies_to_watch.csv, check_status=not_checked).",
        f"4. New titles this iteration: {', '.join(stats.new_titles) if stats.new_titles else 'none'}.",
        f"5. Analytics/corporate over-production check: {analytics} of {total} admitted jobs are "
        f"analyst/ops-titled - {'acceptable' if total and analytics / max(total,1) < 0.25 else 'TOO HIGH, tighten low-priority penalties'}.",
        f"6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards "
        f"rather than title-searching only.",
        f"7. Film-proximity vs acting freedom: mean score of film-side families {top_film:.1f} vs "
        f"freedom-professional {top_free:.1f}; the model is {'not' if top_film <= top_free + 8 else ''} "
        f"over-rewarding film proximity.",
        f"8. Flexible professional alternatives: {fam_counts.get('freedom_professional', 0)} admitted.",
        f"9. Links failing verification: {dead} DEAD, {unverified} still UNCERTAIN above score 55.",
        f"10. Blocked or inaccessible sources needing an alternate route: "
        f"{', '.join(blocked) if blocked else 'none recorded'}.",
    ])


# A board with no job worth showing after this many crawls in a row is "dormant":
# crawled once every DORMANT_DAYS instead of every run, so runs stay fast as the
# employer list grows. One useful job resets the count.
DORMANT_AFTER = 3
DORMANT_DAYS = 30


def due_employers(conn: sqlite3.Connection, limit: int) -> list[sqlite3.Row]:
    """The employers to read next, most worth reading first."""
    return conn.execute(
        "SELECT * FROM employers WHERE (last_checked IS NULL OR last_checked < ?) "
        "AND NOT (COALESCE(empty_crawls, 0) >= ? AND COALESCE(last_crawled, '') > ?) "
        # An employer with somewhere to read (a careers page, board or website) comes
        # before one known only by name, and one never checked before one due again,
        # so new sources are read in the run that adds them.
        "ORDER BY (COALESCE(careers_url, '') <> '' OR COALESCE(website, '') <> '' "
        "OR COALESCE(ats_provider, '') NOT IN ('', 'company_site')) DESC, "
        "(last_checked IS NULL) DESC, (COALESCE(ats_provider, '') NOT IN ('', 'company_site')) DESC, "
        "priority DESC, matching_jobs DESC LIMIT ?",
        (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3 * 86400)), DORMANT_AFTER,
         time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - DORMANT_DAYS * 86400)), limit)
    ).fetchall()


def run_iteration(conn: sqlite3.Connection, f: Fetcher, iteration: int,
                  employer_budget: int = 40, reason: str = "") -> IterationStats:
    stats = IterationStats(iteration=iteration, expansion_reason=reason)
    conn.execute("INSERT OR REPLACE INTO iterations (iteration, started_at) VALUES (?,?)",
                 (iteration, now()))
    conn.commit()

    # Employers that have no known board yet are looked up on the public ATS
    # APIs first; their own websites may be unreachable from this machine.
    from .slugprobe import probe_all
    probed = probe_all(conn, f, limit=employer_budget, verbose=False, iteration=iteration)
    stats.notes.append(f"board probe: {probed['boards_found']} boards found "
                       f"among {probed['probed']} employers without one")

    todo = due_employers(conn, employer_budget)

    for n, emp in enumerate(todo, 1):
        if n % 25 == 0:
            print(f"  crawl: {n} of {len(todo)} employers, {stats.candidates} openings read, "
                  f"{stats.admitted} added", flush=True)
        try:
            crawl_employer(conn, emp, f, stats)
        except Exception as exc:                     # noqa: BLE001
            conn.execute("UPDATE employers SET check_status=?, last_checked=? WHERE employer_id=?",
                         ("error", now(), emp["employer_id"]))
            conn.commit()

    # Title-only listings (Workday) are filled in before anything is verified
    # or reported, then re-scored on the real text.
    from .enrich import enrich_missing
    from .pipeline import rescore_all
    filled = enrich_missing(conn, f)
    if filled["filled"]:
        rescore_all(conn)
    stats.notes.append(f"posting text fetched for {filled['filled']} of {filled['thin_rows']} title-only rows")
    verify_pending(conn, f, stats)
    stats.new_titles = learn_titles(conn)
    expand_employers_from_jobs(conn, stats, f)

    for host, st in f.host_status.items():
        record_source(conn, host, st)
        if st.startswith("blocked"):
            stats.blocked_domains.append(host)

    critique = self_critique(conn, stats)
    conn.execute(
        "UPDATE iterations SET ended_at=?, candidates=?, verified=?, admitted=?, rejected=?, "
        "new_titles=?, new_employers=?, expansion_reason=?, self_critique=? WHERE iteration=?",
        (now(), stats.candidates, stats.verified, stats.admitted, stats.rejected,
         ", ".join(stats.new_titles[:40]), ", ".join(stats.new_employers[:40]),
         "; ".join(filter(None, [stats.expansion_reason, *stats.notes])), critique, iteration))
    conn.commit()
    return stats


def finish_checks(conn: sqlite3.Connection, f: Fetcher, limit: int = 400) -> None:
    """End of a run: check the jobs the rounds did not get to, then score again,
    because a tier depends on the live check and is set before it."""
    from .pipeline import rescore_all
    stats = IterationStats(iteration=0)
    verify_pending(conn, f, stats, limit=limit, min_score=40.0)
    print(f"final checks: {stats.verified} jobs checked, {stats.rejected} closed; {rescore_all(conn)}")


def run(max_iterations: int = 12, employer_budget: int = 40) -> list[IterationStats]:
    conn = connect()
    seed_employers(conn)
    f = Fetcher()
    history: list[IterationStats] = []
    # Continue the numbering: earlier runs' iterations stay in the log.
    first = (conn.execute("SELECT MAX(iteration) m FROM iterations").fetchone()["m"] or 0) + 1
    for i in range(first, first + max_iterations):
        reason = ("first sweep of this run over all watched employers" if i == first else
                  "previous round admitted new jobs; continuing employer + title expansion")
        stats = run_iteration(conn, f, i, employer_budget, reason)
        history.append(stats)
        print(f"[iter {i}] candidates={stats.candidates} admitted={stats.admitted} "
              f"verified={stats.verified} rejected={stats.rejected} dupes={stats.duplicates}", flush=True)
        if plateaued(history):
            print("Marginal discovery has plateaued; stopping.")
            break
    finish_checks(conn, f)
    conn.close()
    return history
