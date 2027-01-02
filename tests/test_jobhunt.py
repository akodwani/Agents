"""Unit tests for the job-discovery scoring and normalisation logic."""

import unittest

from jobhunt.ats import detect_ats
from jobhunt.config.taxonomy import family_for_title
from jobhunt.normalize import (detect_remote, employment_type, estimate_hours,
                               parse_experience, parse_salary, scan_flags)
from jobhunt.pipeline import dedupe_key, valid_application_url
from jobhunt.score import score_job


def _score(title, company, blob, family, **job):
    hours = estimate_hours(title, company, blob, family, job.get("employment_type", ""))
    reds, red_w, greens, green_w = scan_flags(blob)
    job = {"title": title, "company": company, "description": blob, "family": family, **job}
    return score_job(job, hours, reds, red_w, greens, green_w), hours


class TestSalary:
    def test_annual_range(self):
        assert parse_salary("The range is $55,000 - $65,000")[:2] == (55000, 65000)

    def test_hourly_is_annualised(self):
        lo, hi, text = parse_salary("$28.00 - $32.00 per hour")
        assert (lo, hi) == (58240, 66560) and "annualised" in text

    def test_absent(self):
        assert parse_salary("competitive compensation")[2] == "UNKNOWN"


class TestExperience:
    def test_range(self):
        assert parse_experience("1-3 years of relevant experience")[0] == 1.0

    def test_entry_level(self):
        assert parse_experience("This is an entry-level role")[0] == 0.0

    def test_unknown(self):
        assert parse_experience("You will do great work")[0] is None


class TestRemote:
    def test_hybrid_beats_remote_word(self):
        assert detect_remote("New York, NY", "hybrid role, 3 days in office") == "hybrid"

    def test_fully_remote(self):
        assert detect_remote("Remote", "100% remote team") == "remote"

    def test_onsite_default(self):
        assert detect_remote("New York, NY", "in-office 5 days a week") == "onsite"


class TestHours:
    def test_explicit_hours_are_known(self):
        h = estimate_hours("Coordinator", "Museum", "35-hour work week", "freedom_professional")
        assert h.confidence == "KNOWN" and h.low == 35

    def test_set_language_pushes_hours_up(self):
        h = estimate_hours("Production Coordinator", "Indie", "call sheets, shoot days, "
                           "nights and weekends required", "physical_production")
        assert h.midpoint > 50 and h.confidence == "LIKELY"

    def test_inference_is_never_labelled_known(self):
        h = estimate_hours("Research Associate", "Acme", "desk research", "research_writing")
        assert h.confidence in {"LIKELY", "UNCERTAIN"}


class TestScoring:
    def test_remote_35h_research_beats_55h_film_job(self):
        free, _ = _score("Research Associate", "Foundation",
                         "35-hour work week, fully remote, flexible schedule, desk research",
                         "research_writing", remote_status="remote", salary_min=60000,
                         salary_max=60000, employment_type="full_time", years_required=1)
        film, _ = _score("Production Coordinator", "Indie Films",
                         "call sheets, shoot days, nights and weekends required, fast-paced",
                         "physical_production", remote_status="onsite", salary_min=55000,
                         salary_max=55000, employment_type="full_time", years_required=2)
        assert free.total > film.total + 15

    def test_seniority_is_penalised(self):
        res, _ = _score("Senior Director, Development", "Studio", "lead the slate",
                        "entertainment_development", remote_status="hybrid",
                        employment_type="full_time", years_required=8)
        assert res.tier == "REJECT"

    def test_optionality_cannot_outweigh_acting_compatibility(self):
        res, _ = _score("Production Assistant", "Studio",
                        "actors, directors, producers, scripts, on set, festival, premiere, "
                        "nights and weekends required, 60+ hours, unpredictable schedule",
                        "physical_production", remote_status="onsite",
                        employment_type="full_time", years_required=0)
        assert res.optionality <= 5.0 and res.acting < 12

    def test_student_only_posting_is_dropped(self):
        res, _ = _score("Development Intern", "Studio",
                        "must be currently enrolled as a full-time student",
                        "entertainment_development", remote_status="hybrid",
                        employment_type="internship")
        assert res.tier == "REJECT"


class TestPlumbing:
    def test_ats_detection(self):
        assert detect_ats("https://jobs.lever.co/vevo/abc") == ("lever", "vevo")
        assert detect_ats("https://paramount.wd5.myworkdayjobs.com/en-US/Careers")[0] == "workday"

    def test_search_engine_url_is_never_an_application_url(self):
        assert not valid_application_url("https://www.google.com/search?q=jobs")
        assert valid_application_url("https://job-boards.greenhouse.io/a24/jobs/1")

    def test_dedupe_key_ignores_corporate_suffixes(self):
        assert dedupe_key("A24 Films, Inc.", "Development Coordinator", "New York, NY") == \
               dedupe_key("A24", "Development Coordinator I", "New York, NY")

    def test_family_matches_reordered_titles(self):
        assert family_for_title("Coordinator, Development",
                                "unscripted development slate") == "entertainment_development"

    def test_contract_language_detected(self):
        assert employment_type("this is a contract-style engagement") == "contract"


class TestBoardProbe:
    def test_slugs_render_the_whole_name_only(self):
        from jobhunt.slugprobe import candidate_slugs
        slugs = candidate_slugs("The Criterion Collection")
        assert slugs[0] == "criterioncollection"
        assert "criterion" not in slugs          # never a truncation of the name

    def test_board_owner_must_match(self):
        from jobhunt.slugprobe import _name_matches
        assert _name_matches("A24", "A24")
        assert _name_matches("Conde Nast", "Condé Nast".replace("é", "e"))
        assert not _name_matches("Imagine Entertainment", "Imagine Learning")

    def test_short_common_word_names_are_flagged(self):
        from jobhunt.slugprobe import _ambiguous
        assert _ambiguous("Neon")
        assert not _ambiguous("A24")
        assert not _ambiguous("Conde Nast")

    def test_identity_warning_does_not_change_score(self):
        from jobhunt.pipeline import build_row, score_row
        stub = {"title": "Development Coordinator", "company": "Neon",
                "location": "New York, NY", "description": "Read scripts and track the slate.",
                "url": "https://example-ats.test/neon/1", "application_url": "https://example-ats.test/neon/1"}
        plain = score_row(build_row(dict(stub)))
        warned = score_row(build_row(dict(stub, extra_red_flags=["employer identity unconfirmed"])))
        assert plain["score"] == warned["score"]
        assert "employer identity unconfirmed" in warned["red_flags"]


class TestScopeAndIncome:
    def _row(self, **kw):
        from jobhunt.pipeline import build_row, score_row
        stub = {"title": "Research Associate", "company": "Example Foundation",
                "location": "New York, NY", "description": "Research and writing. 35 hours per week.",
                "url": "https://example-ats.test/x/1", "application_url": "https://example-ats.test/x/1"}
        stub.update(kw)
        return score_row(build_row(stub))

    def test_other_city_and_foreign_remote_are_out_of_scope(self):
        assert self._row(location="Los Angeles, CA")["tier"] == "REJECT"
        assert self._row(location="Remote - Poland")["tier"] == "REJECT"
        assert self._row(location="Remote (US)")["tier"] != "REJECT"

    def test_technical_titles_are_not_research_jobs(self):
        eng = self._row(title="Research Scientist / Engineer")
        ra = self._row()
        assert ra["score"] - eng["score"] >= 20

    def test_senior_pay_band_is_penalised(self):
        hi = self._row(description="Research and writing. 35 hours per week. $160,000 - $180,000")
        ok = self._row(description="Research and writing. 35 hours per week. $60,000 - $65,000")
        assert ok["score"] > hi["score"]

    def test_part_time_below_income_floor_is_listed_separately(self):
        pt = self._row(title="Editorial Assistant",
                       description="This part-time position requires 20 hours per week. "
                                   "The range is $70,000 - $85,000.")
        assert pt["tier"] == "PART_TIME"           # ~$39K at 20h, below the $45K floor

    def test_full_time_role_is_not_part_time_tier(self):
        assert self._row(description="35 hours per week. $60,000 - $65,000")["tier"] != "PART_TIME"


class TestReviewFixes:
    def test_consumer_product_development_is_not_film_development(self):
        from jobhunt.normalize import classify_family
        assert classify_family("Product Development Coordinator", "jewelry line")[0] != "entertainment_development"
        assert classify_family("Development Coordinator", "scripted film slate")[0] == "entertainment_development"

    def test_remote_abroad_is_out_of_scope(self):
        from jobhunt.normalize import location_scope
        assert not location_scope("Remote in Saudi Arabia", "remote")[0]

    def test_contract_never_reaches_apply_now(self):
        from jobhunt.score import tier_for
        assert tier_for(80, "LIVE_CONFIRMED", "contract") == "APPLY_GOOD_FIT"
        assert tier_for(80, "LIVE_CONFIRMED", "full_time") == "APPLY_NOW"


class TestCarryoverAndSleep:
    def test_pre_dawn_shift_is_flagged(self):
        reds, w, _, _ = scan_flags("You will be offered the following shift: Monday-Friday; 2:00 AM, ET - 10:00 AM, ET")
        assert "overnight or pre-dawn shift" in reds

    def test_daytime_hours_are_not_flagged(self):
        reds, _, _, _ = scan_flags("Office hours are 9:00 AM - 5:00 PM, Monday to Friday")
        assert "overnight or pre-dawn shift" not in reds

    def test_emotionally_heavy_work_is_flagged(self):
        reds, _, _, _ = scan_flags("HRA Domestic Violence Services Coordinator supporting survivors of abuse")
        assert "emotionally heavy subject matter (carryover risk)" in reds

    def test_eeo_boilerplate_is_not_carryover(self):
        reds, _, _, _ = scan_flags("We do not discriminate on marital status, domestic violence victim status, "
                                   "or arrest record. Applicants who are victims of domestic violence are protected.")
        assert "emotionally heavy subject matter (carryover risk)" not in reds


class TestFamilyEvidence:
    def test_film_family_needs_title_evidence(self):
        from jobhunt.normalize import classify_family
        assert classify_family("Executive Assistant to the President", "production schedule")[0] \
            not in ("physical_production", "entertainment_development")
        assert classify_family("Professional Development Quality Assurance Associate", "")[0] \
            != "entertainment_development"
        assert classify_family("Production Coordinator", "on set")[0] == "physical_production"
        assert classify_family("Coordinator, Development", "scripted slate")[0] == "entertainment_development"

    def test_test_postings_are_penalised(self):
        from jobhunt.score import penalties
        assert penalties("Development Coordinator (TEST)", "", "full_time", None)[0] >= 25


class TestRescoreStable:
    def test_rescoring_keeps_pay_text(self):
        from jobhunt.pipeline import build_row, score_row
        stub = {"title": "Research Associate", "company": "Example", "location": "New York, NY",
                "description": "Pay Range: $58,000 - $62,000. 35 hours per week.",
                "url": "https://example-ats.test/x/9", "application_url": "https://example-ats.test/x/9"}
        first = score_row(build_row(dict(stub)))
        again = score_row(build_row(dict(stub, salary_min=first["salary_min"], salary_max=first["salary_max"],
                                         salary_text="")))
        assert first["salary_text"] != "UNKNOWN"
        assert again["salary_text"] == first["salary_text"]


class TestDec16Fixes:
    def test_state_limited_remote_is_out_of_scope(self):
        from jobhunt.normalize import location_scope
        assert not location_scope("Boston, Massachusetts, United States; Washington, United States (Remote)", "onsite")[0]
        assert location_scope("Boston, MA; New York, NY", "onsite")[0]
        assert location_scope("Remote (US)", "remote")[0]

    def test_same_workable_posting_two_url_forms(self):
        from jobhunt.pipeline import posting_key
        assert posting_key("https://apply.workable.com/fuku/j/37869F91A8/") == \
            posting_key("https://apply.workable.com/j/37869F91A8/apply")
        assert posting_key("https://boards.greenhouse.io/voxmedia/jobs/8282000?gh_jid=8282000") == "8282000"

    def test_licensed_and_hr_systems_roles_penalised(self):
        from jobhunt.score import penalties
        assert penalties("Assistant Athletic Trainer", "", "full_time", None)[0] >= 25
        assert penalties("HRIS Analyst", "", "full_time", None)[0] >= 12


class TestGrowth:
    def test_board_links_in_posting_text_are_found(self):
        from jobhunt.loop import _BOARD_LINK
        text = ("Apply via our sister brand at https://job-boards.greenhouse.io/examplestudio/jobs/123 "
                "or https://jobs.lever.co/othermedia and https://example.com/careers")
        found = _BOARD_LINK.findall(text)
        assert "https://job-boards.greenhouse.io/examplestudio" in found
        assert "https://jobs.lever.co/othermedia" in found
        assert all("example.com" not in u for u in found)

    def test_search_plan_skips_queries_already_run(self):
        import subprocess, json, sys
        out = subprocess.run([sys.executable, "tools/search_plan.py", "-n", "40"],
                             capture_output=True, text=True, check=True).stdout
        queries = [json.loads(l)["query"].lower() for l in out.splitlines() if l.strip()]
        assert "ai content creator new york" not in queries      # ran on 2026-12-16
        assert len(queries) == len(set(queries))


class TestRun5Fixes:
    def test_tier_follows_state_restricted_remote_penalty(self):
        from jobhunt.pipeline import build_row, score_row
        row = score_row(build_row({
            "title": "Social Producer", "company": "Example", "location": "Remote",
            "description": "This role is remote; candidates must be located in California or Texas.",
            "url": "https://example-ats.test/s/1", "application_url": "https://example-ats.test/s/1",
            "verification_status": "LIVE_CONFIRMED"}))
        assert not (row["tier"] == "APPLY_NOW" and row["score"] < 75)

    def test_sales_and_language_titles_penalised(self):
        from jobhunt.score import penalties
        for t in ("Business Development Representative", "GTM Associate", "Cash Applications Specialist"):
            assert penalties(t, "", "full_time", None)[0] >= 12, t
        for t in ("Portuguese (Brazil) Content Operations Specialist",
                  "Content Evaluator – Bilingual (French and English)"):
            assert penalties(t, "", "full_time", None)[0] >= 25, t
        assert penalties("Research Associate", "", "full_time", None)[0] == 0

    def test_very_senior_pay_floor(self):
        from jobhunt.score import penalties
        assert penalties("Specialist", "", "full_time", 180_000)[0] >= 30


class TestRun6Fixes:
    def test_new_york_state_towns_are_not_nyc(self):
        from jobhunt.normalize import location_scope as L
        for loc in ("Glen Cove, New York", "Latham, NY", "Bethpage, NY 11714"):
            assert not L(loc, "onsite")[0], loc
        for loc in ("1 World Trade Center, New York, NY", "Bayside, New York", "Hybrid: New York, NY",
                    "New York", "Brooklyn, New York", "New York, New York, United States",
                    "Long Island City, New York", "New York, NY - Multiple Locations", "New York City",
                    "US New York, New York, United States"):
            assert L(loc, "onsite")[0], loc

    def test_finance_anywhere_in_title_but_not_production_finance(self):
        from jobhunt.score import penalties
        assert penalties("Associate, Reporting & Finance System Administration", "", "full_time", None)[0] >= 12
        assert penalties("Production Finance Coordinator", "", "full_time", None)[0] >= 30   # ruled out 2026-12-17
        assert penalties("Clinical Research Associate", "", "full_time", None)[0] >= 25


class TestRun7Fixes:
    def test_posting_for_another_company_is_flagged(self):
        from jobhunt.normalize import identity_mismatch
        assert identity_mismatch("Aisle And Abroad",
                                 "About Us: Destination Knot is a client-focused coordination company") == "Destination Knot"
        assert identity_mismatch("Hearst", "About Us: Hearst Television is a broadcaster") is None
        assert identity_mismatch("Fuku", "About us: Our team is small and remote") is None
        assert identity_mismatch("Vox Media", "We make great media.") is None

    def test_flagged_posting_is_held_at_research_only(self):
        from jobhunt.pipeline import build_row, score_row
        row = score_row(build_row({
            "title": "Booking Coordinator", "company": "Aisle And Abroad", "location": "Remote (US)",
            "description": "About Us: Destination Knot is a client-focused coordination company. 35 hours per week. $45,000 - $70,000",
            "url": "https://example-ats.test/a/1", "application_url": "https://example-ats.test/a/1",
            "verification_status": "LIVE_CONFIRMED"}))
        assert row["tier"] in ("RESEARCH_ONLY", "REJECT")
        assert "different company" in row["red_flags"]

    def test_region_in_title_and_technical_titles(self):
        from jobhunt.pipeline import build_row, score_row
        from jobhunt.score import penalties
        row = score_row(build_row({"title": "Creative Operations Coordinator (LATAM | Remote)", "company": "X",
                                   "location": "International Remote", "description": "Remote role.",
                                   "url": "https://example-ats.test/l/1", "application_url": "https://example-ats.test/l/1"}))
        assert row["tier"] == "REJECT"
        assert penalties("IT Security Specialist", "", "full_time", None)[0] >= 25
        assert penalties("Corporate M&A Associate", "", "full_time", None)[0] >= 12

    def test_booking_desks_low_priority_but_booking_producer_is_not(self):
        from jobhunt.score import penalties
        assert penalties("Remote | Booking Coordination Specialist | Entry Level", "", "full_time", None)[0] >= 12
        assert penalties("Hotel Reservation Specialist | Remote", "", "full_time", None)[0] >= 12
        assert penalties("Booking Producer, Semafor Video", "", "full_time", None)[0] == 0

    def test_travel_desk_low_priority_but_travel_editorial_is_not(self):
        from jobhunt.score import penalties
        assert penalties("Remote Client Coordination Specialist – Travel Destinations", "", "full_time", None)[0] >= 12
        assert penalties("Editorial Assistant, Conde Nast Traveler", "", "full_time", None)[0] == 0
        assert penalties("Travel Editor", "", "full_time", None)[0] == 0


class TestSmarterGrowth:
    def test_core_title_strips_qualifiers_and_skips_penalised_roles(self):
        import sys
        sys.path.insert(0, "tools")
        from search_plan import core_title
        assert core_title("Project Coordinator (Remote, US) - Brand Team") == "project coordinator"
        assert core_title("Remote | Booking Coordination Specialist | Entry Level") is None   # penalised
        assert core_title("Analyst, Marketing Financial Planning") is None                    # too short once cut
        assert core_title("Senior Producer") is None                                          # seniority

    def test_plan_mixes_sources(self):
        import subprocess, json, sys
        out = subprocess.run([sys.executable, "tools/search_plan.py", "-n", "16"],
                             capture_output=True, text=True, check=True).stdout
        whys = [json.loads(l)["why"] for l in out.splitlines() if l.strip()]
        assert any(w.startswith("same role") for w in whys)
        assert any(w.startswith("title learned") for w in whys)

    def test_dormant_boards_are_skipped_until_their_month_is_up(self):
        import sqlite3, time
        from jobhunt.loop import DORMANT_AFTER, DORMANT_DAYS
        assert DORMANT_AFTER == 3 and DORMANT_DAYS == 30


class TestRun8Fixes:
    def test_night_shift_in_title_is_flagged(self):
        from jobhunt.pipeline import build_row, score_row
        row = score_row(build_row({"title": "Compliance Analyst (Night Shift- Pacific Time)", "company": "X",
                                   "location": "Remote - United States", "description": "Review filings.",
                                   "url": "https://example-ats.test/n/1", "application_url": "https://example-ats.test/n/1"}))
        assert "overnight or pre-dawn shift" in row["red_flags"]

    def test_more_excluded_fields(self):
        from jobhunt.score import penalties
        for t in ("CRO Specialist", "Associate, Tax", "Account Coordinator, Paid Search",
                  "Business Systems Analyst, Procure-to-Pay", "Network Installation Specialist - Journeyman"):
            assert penalties(t, "", "full_time", None)[0] >= 12, t
        assert penalties("Content Writer", "", "full_time", None)[0] == 0



class TestTwoTrackBrief:
    """The candidate's own brief of 2026-12-17."""

    def test_time_and_energy_roles_are_wanted(self):
        from jobhunt.score import penalties
        for t in ("Receptionist", "Recruiting Coordinator", "Scheduling Coordinator", "Front Desk Coordinator",
                  "Administrative Coordinator", "Enrollment Coordinator", "Library Assistant", "Leasing Agent"):
            assert penalties(t, "", "full_time", None)[0] == 0, t

    def test_ruled_out_work_is_excluded(self):
        from jobhunt.score import penalties
        for t in ("Associate Video Editor", "Analyst, Spec Adherence", "Accounts Payable Specialist",
                  "Billing Coordinator", "Financial Analyst", "Sales Associate", "Revenue Operations Analyst"):
            assert penalties(t, "", "full_time", None)[0] >= 30, t
        assert penalties("Assistant Editor, Talk of the Town", "", "full_time", None)[0] == 0

    def test_new_families(self):
        from jobhunt.normalize import classify_family
        assert classify_family("Casting Assistant", "")[0] == "creative_bridge"
        assert classify_family("Showroom Coordinator", "fashion samples")[0] == "creative_bridge"
        assert classify_family("Exam Proctor", "")[0] == "steady_support"

    def test_long_set_days_cost_less_for_creative_bridge(self):
        from jobhunt.score import score_acting
        from jobhunt.normalize import HoursEstimate
        h = HoursEstimate(40, 46, "LIKELY", [])
        bridge, _ = score_acting("onsite", h, ["long shoot days"], [], "creative_bridge", "full_time")
        tv, _ = score_acting("onsite", h, ["long shoot days"], [], "physical_production", "full_time")
        assert bridge > tv

    def test_employer_caution_holds_jobs_at_research_only(self):
        from jobhunt.pipeline import build_row, score_row
        row = score_row(build_row({"title": "Scheduling Coordinator", "company": "Example", "location": "Remote (US)",
                                   "description": "35 hours per week. $55,000 - $60,000",
                                   "url": "https://example-ats.test/c/1", "application_url": "https://example-ats.test/c/1",
                                   "verification_status": "LIVE_CONFIRMED",
                                   "extra_red_flags": ["employer caution: mass-posted look-alike roles"]}))
        assert row["tier"] == "RESEARCH_ONLY"

    def test_recruiting_talent_coordinator_is_steady_not_creative(self):
        from jobhunt.normalize import classify_family
        assert classify_family("Talent Coordinator", "Schedule candidate interviews and onsites for our hiring teams.")[0] == "steady_support"
        assert classify_family("Talent Coordinator", "Coordinate model castings and agency bookings for shoots.")[0] == "creative_bridge"
        assert classify_family("Industry Specialist", "talent and campaign shoot experience a plus")[0] != "creative_bridge"

    def test_resume_drops_are_not_jobs(self):
        from jobhunt.score import penalties
        assert penalties("Join Our Talent Pipeline!", "", "full_time", None)[0] >= 25
        assert penalties("Corporate Talent Community", "", "full_time", None)[0] >= 25


class TestThreeSiteFixes:
    def test_hours_weekly_phrase(self):
        from jobhunt.normalize import estimate_hours
        h = estimate_hours("Membership Services Coordinator", "X", "Standard business hours (35 hours weekly).", "steady_support")
        assert (h.low, h.high, h.confidence) == (35, 35, "KNOWN")

    def test_temp_to_perm_is_staff(self):
        from jobhunt.normalize import employment_type
        assert employment_type("Member Services Coordinator | Temp to Perm | NYC") == "full_time"

    def test_header_full_time_beats_later_freelance(self):
        from jobhunt.normalize import employment_type
        assert employment_type("Production Coordinator New York | Full-time. You will book freelance crew.") == "full_time"

    def test_fashion_production_coordinator_is_bridge(self):
        from jobhunt.normalize import classify_family
        fam, _, _ = classify_family("Production Coordinator",
                                    "Support editorial and campaign shoots for our ready-to-wear collections, casting coordination and samples.")
        assert fam == "creative_bridge"

    def test_freelance_title_and_hourly_slash(self):
        from jobhunt.normalize import employment_type, parse_salary, classify_family
        assert employment_type("x potential for full-time work in the future", title="Freelance Sign Language Talents") == "contract"
        assert parse_salary("base pay ranges up to $17.00 - $23.00/ per hour.")[0] == 35360
        assert classify_family("Studio & Community Associate (Part-Time)", "guest experience, check-ins")[0] == "steady_support"

    def test_forecasting_and_merch_planning_ruled_out(self):
        import re
        from jobhunt.config.taxonomy import CANDIDATE_EXCLUDED_TITLE_PATTERNS as P
        hit = lambda t: any(re.search(p, t, re.I) for p in P)
        assert hit("Ecommerce Analyst, Forecasting & Planning") and hit("Associate Planner") and hit("Demand Planner")
        assert not hit("Event Planner") and not hit("Production Coordinator")


class TestBoardLeads:
    def test_backstage_ids_and_leads_held_at_research(self, tmp_path, monkeypatch):
        from jobhunt.pipeline import posting_key, build_row, score_row
        assert posting_key("https://www.backstage.com/casting/black-sheep-3347277/production-assistant-5691578/") == "5691578"
        assert posting_key("https://www.backstage.com/casting/production-coordinator-x-3027737/") == "3027737"
        row = build_row({"title": "Production Coordinator", "company": "The Second City", "location": "New York, NY",
                         "description": "Part-time production coordinator at a comedy training center.",
                         "official_job_url": "https://www.backstage.com/casting/x-3027737/",
                         "application_url": "https://www.backstage.com/casting/x-3027737/", "ats_provider": "backstage",
                         "extra_red_flags": ["board blocks checks: backstage listing found through search only"]})
        assert score_row(row)["tier"] in ("RESEARCH_ONLY", "REJECT")

    def test_blocking_boards_never_verified(self):
        from jobhunt.loop import BLOCKING_BOARDS
        assert {"backstage", "mandy"} <= BLOCKING_BOARDS


class TestCareerSites:
    def test_challenge_page_is_a_block(self):
        from jobhunt.fetch import CHALLENGE, _policy_refusal
        assert CHALLENGE.search("<title>Attention Required! | Cloudflare</title>")
        assert CHALLENGE.search("<title>Just a moment...</title>")
        assert not CHALLENGE.search("<title>Careers at Example</title>")
        assert _policy_refusal(Exception("Tunnel connection failed: 403 Forbidden"))
        assert not _policy_refusal(Exception("Unable to connect to proxy"))

    def test_industry_board_page_keeps_only_the_employers_postings(self, monkeypatch):
        from jobhunt import discover
        from jobhunt.fetch import Response
        html = ('Showing 1&ndash;1 of 1 Grant Wilfley Casting jobs '
                '<a href="/grant-wilfley-casting-inc/casting-assistant/job/534343/">a</a>'
                '<a href="/the-medina-company/executive-assistant/job/538235/">featured</a>')
        class F:
            def get(self, url, **kw):
                return Response(url, 200, html, True, "", url)
        out = discover.scrape_careers_page("https://www.entertainmentcareers.net/c-grant-wilfley-casting-jobs/", F())
        assert [o["url"].split("/")[3] for o in out] == ["grant-wilfley-casting-inc"]
        empty = html.replace("Showing 1&ndash;1 of 1", "Showing 0&ndash;0 of 0")
        class G(F):
            def get(self, url, **kw):
                return Response(url, 200, empty, True, "", url)
        assert discover.scrape_careers_page("https://www.entertainmentcareers.net/c-grant-wilfley-casting-jobs/", G()) == []


class TestDirectories:
    def test_names_and_near_duplicates(self):
        import sys
        sys.path.insert(0, "tools")
        from directories import nice_name, _norm
        assert nice_name("THE METROPOLITAN MUSEUM OF ART INC") == "Metropolitan Museum of Art"
        assert nice_name("LOCAL INITIATIVES SUPPORT CORPORATION") == "Local Initiatives Support Corporation"
        assert nice_name("92ND STREET Y") == "92nd Street Y"
        assert _norm("Research Foundation of the City University of New York").startswith(_norm("Research Foundation CUNY"))

    def test_sector_sweep_queries_exist(self):
        import sys
        sys.path.insert(0, "tools")
        import search_plan
        assert len(search_plan.SECTORS) >= 25 and "applytojob.com" in search_plan.ATS_DOMAINS

    def test_run_command_can_reach_the_directory_tool(self):
        import jobhunt.cli as cli
        assert cli.Path(cli.__file__).resolve().parents[1].joinpath("tools", "directories.py").exists()


class TestTempJobsAndFinalChecks:
    def test_stated_contract_beats_board_label(self):
        text = "<p>This is a contract role with anticipation to last until June 2027.</p>"
        assert employment_type(text, "Full-time", "Recruiting Coordinator") == "contract"
        assert employment_type("", "full_time", "Personnel Coordinator (Temporary)") == "contract"
        assert employment_type("You will draft each contract.", "Full-time", "Contract Administrator") == "full_time"
        assert employment_type("This is a temporary position with the potential to be converted to permanent.",
                               "full_time", "Assistant") == "full_time"

    def test_temp_job_past_its_end(self):
        from jobhunt.normalize import temp_already_over
        t = "This is a temporary position with an expected duration through July-August 2026."
        assert temp_already_over(t, (2026, 12)) == "August 2026"
        assert temp_already_over(t.replace("2026", "2027"), (2026, 12)) == ""
        assert temp_already_over("Permanent role. Budget cycle ran through June 2020.", (2026, 12)) == ""

    def test_payment_work_is_excluded(self):
        import re
        from jobhunt.config.taxonomy import CANDIDATE_EXCLUDED_TITLE_PATTERNS as P
        assert any(re.search(p, "Talent Payment Coordinator", re.I) for p in P)

    def test_checks_reach_unchecked_jobs_and_refresh_tiers(self, tmp_path, monkeypatch):
        import sqlite3
        import jobhunt.loop as loop
        import jobhunt.pipeline as pipeline
        from jobhunt.db import now
        conn = sqlite3.connect(":memory:")
        conn.row_factory = sqlite3.Row
        conn.execute("CREATE TABLE jobs (job_id TEXT, title TEXT, company TEXT, score REAL, tier TEXT, ats_provider TEXT,"
                     "application_url TEXT, official_job_url TEXT, source_discovered_from TEXT, verification_status TEXT,"
                     "verification_timestamp TEXT, verification_evidence TEXT)")
        for jid, score, tier, ats, ts in [("unclear_today", 90, "STRETCH", "lever", now()),
                                          ("never", 60, "STRETCH", "lever", ""),
                                          ("captcha", 95, "RESEARCH_ONLY", next(iter(loop.BLOCKING_BOARDS)), ""),
                                          ("rejected", 80, "REJECT", "lever", "")]:
            conn.execute("INSERT INTO jobs VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                         (jid, jid, "X", score, tier, ats, "u/" + jid, "", "", "UNCERTAIN", ts, ""))
        seen, rescored = [], []
        monkeypatch.setattr(loop, "verify", lambda url, *a, **k: seen.append(url) or {
            "verification_status": "LIVE_CONFIRMED", "verification_timestamp": now(), "verification_evidence": "t"})
        monkeypatch.setattr(pipeline, "rescore_all", lambda c: rescored.append(1) or {})
        loop.finish_checks(conn, None, limit=1)
        assert seen == ["u/never"] and rescored

    def test_board_is_asked_when_the_link_is_on_the_company_site(self):
        import json
        from jobhunt.fetch import Response
        from jobhunt.verify import ats_api_status, verify
        class F:
            asked = []
            def get(self, url, **kw):
                self.asked.append(url)
                if "boards-api" in url:
                    return Response(url, 200, json.dumps({"id": 5}), True, "", url)
                if "bamboohr" in url:
                    return Response(url, 200, json.dumps({"result": {"jobOpening": {"jobOpeningStatus": "Closed"}}}), True, "", url)
                return Response(url, 0, "", False, "host refused by network policy; not retried")
        link = "https://www.example.com/careers?gh_jid=5"
        assert verify(link, "T", "Example", F(), gh_board="example")["verification_status"] == "LIKELY_LIVE"
        assert "https://boards-api.greenhouse.io/v1/boards/example/jobs/5" in F.asked
        assert ats_api_status(link, F()) == (None, "")
        assert ats_api_status("https://x.bamboohr.com/careers/9", F())[0] == "closed"


class TestPdfPostingsAndEmptyPages(unittest.TestCase):
    PAGE = ("<html><body>\n<p>After</p>\n<p>School</p>\n<p>Group</p>\n<p>Leader</p>\n<p>STATUS:</p>\n"
            "<p>Reports To: Manager of Exhibits</p>\n<p>Responsibilities and qualifications at Brooklyn, NY 11213</p>\n</body></html>")

    def test_pdf_links_that_are_postings(self):
        from jobhunt.discover import pdf_posting
        self.assertTrue(pdf_posting("https://x.org/uploads/BCM_Manager_Visitor_Engagement_Public_Programs.pdf"))
        self.assertTrue(pdf_posting("https://x.org/uploads/BCM-2026-Animal-Maintainer-JD.pdf"))
        self.assertTrue(pdf_posting("https://x.edu/files/pdf/jobs/hcm_pt_office_assistant.pdf"))
        for other in ("WHAT-WE-OFFER-BENEFITS.pdf", "paris_review_intern_application.pdf", "map.pdf"):
            self.assertFalse(pdf_posting("https://x.org/uploads/" + other), other)

    def test_pdf_title_is_the_heading_not_the_supervisor(self):
        from jobhunt.discover import pdf_detail
        d = pdf_detail({"url": "https://x.org/a.pdf"}, self.PAGE)
        self.assertEqual(d["title"], "After School Group Leader")
        self.assertEqual(d["location"], "Brooklyn, NY")

    def test_pdf_title_label_split_into_words(self):
        from jobhunt.discover import pdf_detail
        words = "Job Title Email & Design Associate Bene\ufb01ts 403(b) Schedule Full Time. Acme is seeking a designer".split()
        d = pdf_detail({"url": "https://x.org/a.pdf"}, "\n".join(f"<p>{w}</p>" for w in words))
        self.assertEqual(d["title"], "Email & Design Associate")

    def test_pdf_is_never_confirmed_live(self):
        from jobhunt.fetch import Response
        from jobhunt.verify import verify
        page = self.PAGE.replace("Leader</p>", "Leader</p>\n<p>After School Group Leader. Apply to jobs@x.org</p>")

        class F:
            def get(self, url, **k):
                return Response(url, 200, page, True, "", url)
        v = verify("https://x.org/a.pdf", "After School Group Leader", "", F(), use_browser=False)
        self.assertEqual(v["verification_status"], "LIKELY_LIVE")

    def test_page_that_says_no_openings_yields_nothing(self):
        from jobhunt.discover import scrape_careers_page
        from jobhunt.fetch import Response
        for line in ("There are currently no job openings at Aperture.", "There are no open positions available right now.",
                     "There are currently no open opportunities.", "JOB OPENING\n No items found.",
                     "There are no jobs listed at this time.", "At the moment, we don't have any open positions.",
                     "Please check back for future job listings."):
            class F:
                def get(self, url, **k):
                    return Response(url, 200, f"<html><body><h1>Careers</h1><p>{line}</p></body></html>", True, "", url)
            self.assertEqual(scrape_careers_page("https://x.org/careers", F()), [], line)


class TestOpeningsWrittenOnTheCareersPage(unittest.TestCase):
    BODY = "<p>Responsibilities: " + "greet visitors and keep the calendar. " * 12 + "</p>"

    def scrape(self, html, url="https://x.org/careers-page"):
        from jobhunt.discover import scrape_careers_page
        from jobhunt.fetch import Response

        class F:
            def get(self, u, **k):
                return Response(u, 200, html, True, "", u)
        return scrape_careers_page(url, F())

    def test_titles_are_taken_out_of_the_blurb(self):
        from jobhunt.discover import tidy_place, tidy_title
        for raw, want in (("Drama Desk Award-winning TADA! Youth Theater actively seeks a House Manager for", "House Manager"),
                          ("TADA! Youth Theater Summer Camp Assistants TADA! is seeking Camp Assistants to", "Camp Assistants"),
                          ("The Acting Company | General Manager | External Recruitment Posting", "General Manager"),
                          ("Marketing & Communications Associate About the Role", "Marketing & Communications Associate"),
                          ("Job Description MT TAs", "MT TAs"), ("Coordinator | Brooklyn", "Coordinator"),
                          ("Casting Assistant", "Casting Assistant")):
            self.assertEqual(tidy_title(raw), want)
        self.assertEqual(tidy_place("</strong>Queensborough CC"), "Queensborough CC")

    def test_a_run_of_dates_that_has_passed_is_over(self):
        import datetime as dt
        from jobhunt.extract import run_ended
        now, up = dt.date(2027, 1, 2), "https://x.org/wp-content/uploads/2026/04/a.pdf"
        self.assertEqual(run_ended(up, "November 12-December 17 (5 weeks) Rehearsal: November 14-22", now), "2026-12-17")
        self.assertEqual(run_ended(up, "Camp: June 15-Sept 4", now), "2026-09-04")
        self.assertEqual(run_ended("https://x.org/a.pdf", "Camp: June 15-Sept 4", now), "")      # no year known
        self.assertEqual(run_ended("https://x.org/wp-content/uploads/2026/12/a.pdf",
                                   "January 21-23; January 21-February 15, 2027", now), "")
        self.assertEqual(run_ended(up, "Full-time, open until filled. Posted May 3.", now), "")

    def test_house_manager_is_front_of_house_not_management(self):
        from jobhunt.loop import title_relevant
        from jobhunt.score import penalties
        self.assertTrue(title_relevant("House Manager"))
        self.assertEqual(penalties("House Manager", "", "part_time", None)[0], 0)
        for t in ("General Manager", "Front of House Manager", "Warehouse Manager"):
            self.assertGreaterEqual(penalties(t, "", "full_time", None)[0], 25, t)

    def test_pdf_with_one_word_per_line_is_rejoined(self):
        from jobhunt.discover import pdf_detail
        words = ("TADA! Youth Theater seeks a House Manager for its musical. Responsibilities: " + "seat the audience " * 25).split()
        d = pdf_detail({"url": "https://x.org/House-Manager.pdf"}, "".join(f"<p>{w}</p>" for w in words))
        self.assertEqual(d["title"], "House Manager")
        self.assertIn("seeks a House Manager for its musical", d["description"])

    def test_check_back_line_does_not_hide_an_opening(self):
        jobs = self.scrape(f"<h2>House Manager</h2>{self.BODY}<h2>Later</h2><p>Check back for future openings.</p>")
        self.assertEqual([j["title"] for j in jobs], ["House Manager"])

    def test_applicantstack_postings_are_read(self):
        jobs = self.scrape('<a href="/x/detail/a2u39t8pfzjt">Group Leader</a><a href="/x/login">Log in</a>',
                           "https://arete.applicantstack.com/x/openings")
        self.assertEqual([j["url"] for j in jobs], ["https://arete.applicantstack.com/x/detail/a2u39t8pfzjt"])

    def test_each_heading_is_its_own_posting(self):
        jobs = self.scrape(f"<h2>Front Desk Associate</h2>{self.BODY}<h3>Location: Brooklyn, NY</h3>"
                           f"<h2>House Manager</h2>{self.BODY}<h2>About us</h2><p>We hire Editors.</p>")
        self.assertEqual([j["title"] for j in jobs], ["Front Desk Associate", "House Manager"])
        self.assertEqual(jobs[1]["url"], "https://x.org/careers-page#house-manager")
        self.assertNotIn("About us", jobs[1]["description"])
        self.assertFalse(any(j["needs_detail"] for j in jobs))

    def test_title_label_and_pdf_sections(self):
        jobs = self.scrape(f"<h4>Jobs</h4><strong>Title: Office Manager</strong>{self.BODY}")
        self.assertEqual(jobs[0]["title"], "Office Manager")
        jobs = self.scrape('<h5>Office Manager</h5><a href="/files/abc123.pdf">Apply</a>')
        self.assertEqual(jobs[0]["url"], "https://x.org/files/abc123.pdf")

    def test_assets_and_templates_are_not_postings_and_http_links_are_upgraded(self):
        jobs = self.scrape('<a href="/careers/{{{data.link}}}">x</a><link href="/wp-content/plugins/a/view/b.css">'
                           '<a href="http://x.org/up/Email-Design-Associate.pdf">Email Design Associate</a>')
        self.assertEqual([j["url"] for j in jobs], ["https://x.org/up/Email-Design-Associate.pdf"])

    def test_a_careers_page_with_no_role_on_it_is_not_a_job(self):
        from jobhunt.discover import fill_detail
        from jobhunt.fetch import Response
        html = "<title>Join the Team</title><p>We value people.</p>"

        class F:
            def get(self, u, **k):
                return Response(u, 200, html, True, "", u)
        stub = self.scrape(html)[0]
        self.assertIsNone(fill_detail(stub, F()))

    def test_menu_text_is_not_an_employer(self):
        from jobhunt.loop import _MENU_WORDS
        self.assertTrue(_MENU_WORDS.search("Events Academic Partners Media"))
        self.assertFalse(_MENU_WORDS.search("Lupine Pictures"))


class TestDuplicatesRateLimitsAndExclusions(unittest.TestCase):
    def test_shared_company_text_does_not_merge_different_jobs(self):
        from jobhunt.pipeline import same_title
        self.assertFalse(same_title("HR Assistant", "Digital Marketing & Analytics Associate"))
        self.assertFalse(same_title("Box Office Associate", "Marketing Associate"))
        self.assertTrue(same_title("Coordinator, Events", "Events Coordinator"))

    def test_store_keeps_both_jobs(self):
        import sqlite3
        from jobhunt import db
        from jobhunt.pipeline import find_duplicate
        c = sqlite3.connect(":memory:")
        c.row_factory = sqlite3.Row
        c.execute("CREATE TABLE jobs (job_id TEXT, title TEXT, company TEXT, description TEXT, dedupe_key TEXT, "
                  "application_url TEXT, official_job_url TEXT, ats_provider TEXT)")
        text = "Mark Morris Dance Group is a company of dancers. " * 60
        c.execute("INSERT INTO jobs VALUES ('1','Marketing Associate','MMDG',?,'k1','','','greenhouse')", (text,))
        row = {"job_id": "2", "title": "HR Assistant", "company": "MMDG", "description": text, "dedupe_key": "k2"}
        self.assertIsNone(find_duplicate(c, row))
        self.assertEqual(find_duplicate(c, {**row, "title": "Associate, Marketing"}), "1")

    def test_workday_429_is_not_an_empty_board(self):
        from jobhunt.ats import RateLimited, Workday

        class R:
            status_code = 429

        class F:
            timeout = 5

            class session:
                @staticmethod
                def post(*a, **k):
                    return R()
        Workday._last, Workday.limited = 0.0, False
        try:
            with self.assertRaises(RateLimited):
                Workday.list_jobs("x|wd1|y", F())
            self.assertTrue(Workday.limited)
        finally:
            Workday.limited = False

    def test_dean_and_video_production_are_ruled_out(self):
        from jobhunt.score import penalties
        self.assertGreaterEqual(penalties("Dean Coordinator", "", "full_time", None)[0], 30)
        self.assertEqual(penalties("Assistant to the Dean", "", "full_time", None)[0], 0)
        self.assertEqual(penalties("Coordinator, Dean's Office", "", "full_time", None)[0], 0)
        self.assertGreater(penalties("Digital Producer", "experience producing high-quality videos", "full_time", None)[0], 10)

    def test_page_listing_several_jobs_is_not_one_posting(self):
        from jobhunt.discover import fill_detail
        from jobhunt.fetch import Response
        page = ("<html><body><h1>Careers</h1><p>Full-Time Positions Development Officer, New York</p>"
                "<p>Part-Time Positions Administrative Assistant, Chicago</p></body></html>")

        class F:
            def get(self, url, **k):
                return Response(url, 200, page, True, "", url)
        self.assertIsNone(fill_detail({"url": "https://x.org/careers"}, F()))

    def test_school_finance_and_specialist_noise(self):
        from jobhunt.score import penalties
        for bad in ("Fraud Risk Support Analyst", "Portfolio and Trading Associate", "Learning Specialist K-12",
                    "Quantitative Researcher, Healthcare", "Collections and Landlord/Tenant Administration Associate",
                    "Teaching Assistant K-12"):
            self.assertGreaterEqual(penalties(bad, "", "full_time", None)[0], 12, bad)
        for good in ("Corporate Receptionist", "Registrar Associate", "Office Coordinator - NYC", "Recruiting Coordinator",
                     "Collections Assistant, Costume Institute", "Newsroom Operations Coordinator", "Library Assistant"):
            self.assertEqual(penalties(good, "", "full_time", None)[0], 0, good)

    def test_feeds_and_archives_are_not_postings(self):
        from jobhunt.discover import scrape_careers_page
        from jobhunt.fetch import Response
        page = ('<a href="https://x.org/careers/feed/">f</a><a href="https://x.org/careers?format=rss">r</a>'
                '<a href="https://x.org/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fx.org%2Fcareers%2F">o</a>'
                '<a href="https://x.org/es/careers/">Es</a><a href="https://x.org/careers/about-us">A</a>'
                '<a href="https://x.org/category/jobs/">c</a><a href="data:text/css;base64,/jobs/x">d</a>'
                '<a href="https://x.org/jobs/SignOut/">s</a>'
                '<a href="https://x.org/_files/ugd/be4a1f_9f03aa12bc34de56.pdf">Activity Specialist</a>'
                '<a href="https://x.org/_files/ugd/be4a1f_1111aa12bc34de56.pdf">Annual Report</a>'
                '<a href="https://x.org/files/Facilities-Technician.pdf">pdf</a>'
                '<a href="https://x.org/careers/gallery-associate">Gallery Associate</a>')

        class F:
            def get(self, url, **k):
                return Response(url, 200, page, True, "", url)
        got = {j["url"] for j in scrape_careers_page("https://x.org/careers", F())}
        self.assertEqual(got, {"https://x.org/_files/ugd/be4a1f_9f03aa12bc34de56.pdf",
                               "https://x.org/files/Facilities-Technician.pdf",
                               "https://x.org/careers/gallery-associate"})

    def test_title_and_place_are_tidied(self):
        from jobhunt.discover import tidy_place, tidy_title
        for raw, want in (("We\u2019re Hiring: Development Associate", "Development Associate"),
                          ("Apply for Program Manager at Young Judaea!", "Program Manager"),
                          ("Assistant Director of Horticulture 09142026", "Assistant Director of Horticulture"),
                          ("Senior Construction Manager 11 4 25", "Senior Construction Manager"),
                          ("Director of Development ORGANIZATION BACKGROUND", "Director of Development"),
                          ("director of education", "Director of Education"),
                          ("Teaching Artist, Grades 9-12", "Teaching Artist, Grades 9-12"),
                          ("Library Assistant 2026", "Library Assistant 2026")):
            self.assertEqual(tidy_title(raw), want)
        self.assertEqual(tidy_place("This is an on-site (890 & 280 Broadway, NYC) position."), "890 & 280 Broadway, NYC")
        self.assertEqual(tidy_place("New "), "New York, NY")
        self.assertEqual(tidy_place("Brooklyn, NY"), "Brooklyn, NY")

    def test_video_producer_and_editor_is_ruled_out(self):
        from jobhunt.score import penalties
        self.assertGreaterEqual(penalties("Social Video Producer and Editor", "", "full_time", None)[0], 30)
        self.assertEqual(penalties("Editorial Assistant", "", "full_time", None)[0], 0)

    def test_menu_item_on_a_careers_page_is_not_an_opening(self):
        from jobhunt.ats import detect_ats
        from jobhunt.discover import fill_detail
        from jobhunt.fetch import Response

        def read(page):
            class F:
                def get(self, url, **k):
                    return Response(url, 200, page, True, "", url)
            return fill_detail({"url": "https://x.org/jobs", "is_careers_page": True}, F())
        self.assertIsNone(read("<title>Jobs at X</title><p>Our products: Library Assistant and more. About us.</p>"))
        got = read("<title>Working with us</title><p>We seek a full-time Casting Assistant. Responsibilities: scheduling.</p>")
        self.assertEqual(got["title"], "Casting Assistant")
        self.assertEqual(detect_ats("https://app.teamtailor.com/companies/x"), (None, None))
        self.assertEqual(detect_ats("https://acme.teamtailor.com/jobs"), ("teamtailor", "acme"))


class TestCrawlOrderAndProbe:
    def _db(self, tmp_path):
        from jobhunt.db import connect
        return connect(tmp_path / "t.db")

    def test_new_careers_sites_come_before_names_with_nowhere_to_read(self, tmp_path):
        from jobhunt.loop import due_employers
        conn = self._db(tmp_path)
        for eid, url, checked in (("name-only", "", None), ("read-before", "https://a.org/jobs", "2020-01-01T00:00:00Z"),
                                  ("new-site", "https://b.org/jobs", None)):
            conn.execute("INSERT INTO employers (employer_id, name, careers_url, last_checked) VALUES (?,?,?,?)",
                         (eid, eid, url, checked))
        self_order = [r["employer_id"] for r in due_employers(conn, 10)]
        assert self_order == ["new-site", "read-before", "name-only"]

    def test_probing_side_by_side_finds_and_logs_the_same_as_one_by_one(self, tmp_path, monkeypatch):
        from jobhunt import slugprobe
        asked = []

        def fake(provider, answer):
            def fn(slug, f):
                asked.append((provider, slug))
                return answer.get(slug, (False, None, 0))
            return fn
        monkeypatch.setattr(slugprobe, "PROBERS", [
            ("greenhouse", fake("greenhouse", {"acmestage": (True, "Someone Else", -1)})),
            ("workable", fake("workable", {})),
            ("lever", fake("lever", {"acmestage": (True, None, 4)})),
            ("ashby", fake("ashby", {}))])
        conn = self._db(tmp_path)
        for n in ("Acme Stage", "Nobody Here"):
            conn.execute("INSERT INTO employers (employer_id, name) VALUES (?,?)", (n, n))
        got = slugprobe.probe_all(conn, None, limit=10, verbose=False)
        assert got == {"probed": 2, "boards_found": 1}
        row = conn.execute("SELECT * FROM employers WHERE name='Acme Stage'").fetchone()
        assert (row["ats_provider"], row["ats_slug"]) == ("lever", "acmestage")   # another firm's board is refused
        assert len(asked) == len(set(asked))                                       # nothing asked twice
        asked.clear()
        slugprobe.probe_all(conn, None, limit=10, verbose=False)
        assert not asked                                                           # misses are remembered

    def test_reading_a_known_job_again_keeps_its_history(self, tmp_path):
        from jobhunt.pipeline import store
        conn = self._db(tmp_path)
        raw = {"title": "Studio Coordinator", "company": "Acme Stage", "location": "New York, NY",
               "application_url": "https://job-boards.greenhouse.io/acme/jobs/123456", "description": "Schedule rooms. " * 40}
        jid, first = store(conn, raw)
        conn.execute("UPDATE jobs SET first_seen='2026-09-01T00:00:00Z', verification_status='LIVE_CONFIRMED', "
                     "verification_timestamp='2026-12-30T00:00:00Z' WHERE job_id=?", (jid,))
        again, second = store(conn, {**raw, "description": ""})      # a title-only listing this time
        row = conn.execute("SELECT * FROM jobs").fetchall()
        assert (first, second, again, len(row)) == ("inserted", "seen_again", jid, 1)
        assert row[0]["first_seen"].startswith("2026-09-01")
        assert row[0]["verification_status"] == "LIVE_CONFIRMED"
        assert row[0]["verification_timestamp"] == "2026-12-30T00:00:00Z"
        assert "Schedule rooms" in row[0]["description"]
        conn.execute("UPDATE jobs SET verification_status='DEAD', tier='REJECT'")
        store(conn, raw)
        assert conn.execute("SELECT verification_status FROM jobs").fetchone()[0] == "UNCERTAIN"

    def test_a_page_that_names_its_job_is_believed(self):
        from jobhunt.discover import fill_detail
        from jobhunt.fetch import Response

        class F:
            def get(self, url, **k):
                return Response(url, 200, "<title>Production Accountant, 60 Minutes Job Details | Paramount</title>"
                                          "<p>Reports to the Executive Producer.</p>", True, "", url)
        got = fill_detail({"url": "https://careers.paramount.com/job/x/1/"}, F())
        assert got["title"] == "Production Accountant, 60 Minutes"
