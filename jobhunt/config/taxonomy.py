"""Title taxonomy, job families, query templates and exclusion rules.

The taxonomy is *evidence-driven*: `learned_titles.json` is written back by the
loop whenever a high-scoring job shows up under a title we did not anticipate,
and those titles are folded into the next round of queries.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

LEARNED_PATH = Path(__file__).resolve().parents[2] / "data" / "learned_titles.json"

# --------------------------------------------------------------------------
# Families. `interest` feeds scoring category 3 (subject-matter interest).
# --------------------------------------------------------------------------
FAMILIES: dict[str, dict] = {
    "entertainment_development": {
        "tier": "A",
        "interest": 15,
        "film_relevance": "high",
        "titles": [
            "development assistant", "development coordinator", "development associate",
            "creative development assistant", "creative development coordinator",
            "film development assistant", "tv development assistant",
            "television development coordinator", "scripted development coordinator",
            "unscripted development coordinator", "development researcher",
            "story researcher", "script reader", "story editor assistant",
            "coverage reader", "creative executive assistant", "acquisitions assistant",
            "acquisitions coordinator", "programming assistant", "programming coordinator",
            "content development coordinator", "talent and development coordinator",
            "development executive assistant", "creative affairs coordinator",
            "current programming assistant", "literary assistant", "story analyst",
        ],
        "keywords": [
            "script coverage", "development slate", "pitch materials", "loglines",
            "reads scripts", "creative notes", "writers", "showrunner", "greenlight",
            "ip", "book scouting", "development team",
        ],
    },
    "physical_production": {
        "tier": "A",
        "interest": 13,
        "film_relevance": "high",
        "titles": [
            "production coordinator", "production associate", "production assistant",
            "production office coordinator", "studio production coordinator",
            "production management assistant", "physical production assistant",
            "physical production coordinator", "production operations coordinator",
            "production planning coordinator",
            "film budget coordinator",
            "production accountant assistant", "post production coordinator",
            "post-production coordinator", "creative production coordinator",
            "associate producer", "junior producer", "production researcher",
            "production supervisor assistant", "production operations associate",
            "studio operations coordinator", "content operations coordinator",
        ],
        "keywords": [
            "call sheets", "production schedule", "budget actualization", "cost report",
            "crew", "line producer", "shoot", "scheduling", "vendor", "purchase order",
            "production logistics", "studio operations",
        ],
    },
    "ai_creative_production": {
        "tier": "A",
        "interest": 14,
        "film_relevance": "medium",
        "titles": [
            "ai content creator", "generative ai creator", "ai video producer",
            "ai video creator", "ai creative associate", "generative media associate",
            "creative ai specialist", "ai production associate", "ai content producer",
            "synthetic media producer", "ai visual artist", "ai creative producer",
            "creative technology assistant", "generative content specialist",
            "emerging media assistant", "creative innovation associate",
            "creative technologist", "creative tools associate", "ai workflow specialist",
            "ai creative strategist", "generative video artist", "ai motion designer",
            "prompt engineer creative", "ai storyteller", "creative prototyper",
        ],
        "keywords": [
            "midjourney", "runway", "sora", "veo", "kling", "comfyui", "stable diffusion",
            "generative video", "image generation", "text-to-video", "creative prototyping",
            "visual development", "three.js", "webgl", "ai filmmaking",
        ],
    },
    "research_writing": {
        "tier": "B",
        "interest": 11,
        "film_relevance": "low",
        "titles": [
            "research associate", "research assistant", "content researcher",
            "editorial researcher", "media researcher", "entertainment researcher",
            "film researcher", "writer researcher", "content writer",
            "editorial assistant", "research coordinator", "cultural researcher",
            "trend researcher", "creative researcher", "insights associate",
            "insights analyst", "knowledge analyst", "research analyst",
            "archival researcher", "clearance researcher", "fact checker",
        ],
        "keywords": [
            "desk research", "secondary research", "synthesize", "briefs", "reports",
            "trend", "culture", "editorial", "fact-check", "archival",
        ],
    },
    "content_media": {
        "tier": "B",
        "interest": 10,
        "film_relevance": "medium",
        "titles": [
            "content coordinator", "content associate", "editorial coordinator",
            "video content coordinator", "creative content associate",
            "multimedia coordinator", "media coordinator", "content producer",
            "content operations associate", "creative coordinator",
            "junior creative producer", "digital content coordinator",
            "video production coordinator", "programming operations coordinator",
        ],
        "keywords": [
            "content calendar", "video assets", "editorial workflow", "cms",
            "asset management", "publishing", "creative brief",
        ],
    },
    # Creative bridge: support for producers, casting teams and fashion studios.
    "creative_bridge": {
        "tier": "A",
        "interest": 15,
        "film_relevance": "high",
        "titles": [
            "casting assistant", "casting associate", "casting coordinator", "casting and media assistant",
            "talent coordinator", "talent assistant", "booking assistant", "model booking assistant",
            "agency assistant", "showroom coordinator", "showroom assistant", "sample coordinator",
            "sample trafficker", "sample room coordinator", "photo studio coordinator", "studio coordinator",
            "studio operations coordinator", "shoot coordinator", "photo production coordinator",
            "fashion production coordinator", "creative operations coordinator", "styling assistant",
            "wardrobe assistant", "fit model", "fitting coordinator", "ecommerce production coordinator",
            "photo studio assistant", "set assistant",
        ],
        "keywords": [
            "fashion", "shoot", "samples", "casting", "audition", "model", "showroom", "styling",
            "wardrobe", "lookbook", "campaign shoot", "photo studio", "on set", "talent",
        ],
    },
    # Time & energy: straightforward duties with a clear end to the day.
    "steady_support": {
        "tier": "C",
        "interest": 10,
        "film_relevance": "none",
        "titles": [
            "studio & community associate", "studio and community associate", "studio associate", "community associate",
            "guest experience associate", "front of house associate",
            "enrollment coordinator", "enrollment specialist", "enrollment assistant",
            "admissions assistant", "admissions coordinator", "membership services coordinator",
            "membership associate", "member services associate", "library assistant", "library associate",
            "circulation assistant", "exam proctor", "test proctor", "testing center coordinator",
            "test administrator", "interview scheduler", "recruiting coordinator", "scheduling coordinator",
            "scheduling assistant", "leasing agent", "leasing consultant", "leasing associate",
            "receptionist", "front desk coordinator", "front desk associate", "front of house associate",
            "visitor services associate", "guest services associate", "dog walker", "pet care associate",
            "office coordinator",
        ],
        "keywords": [
            "enrollment", "admissions", "membership", "library", "proctor", "exam", "leasing",
            "showings", "reception", "front desk", "visitor", "guest services", "dog",
        ],
    },
    "freedom_professional": {
        "tier": "C",
        "interest": 8,
        "film_relevance": "none",
        "titles": [
            "remote research associate", "remote writer", "project coordinator",
            "program coordinator", "operations coordinator", "content specialist",
            "knowledge management specialist", "research operations coordinator",
            "documentation specialist", "technical writer", "proposal coordinator",
            "grants coordinator", "ai evaluator", "ai trainer", "ai tutor",
            "data annotation specialist", "quality analyst content", "community coordinator",
            "administrative coordinator", "executive coordinator", "program associate",
            "membership coordinator", "events coordinator",
        ],
        "keywords": [
            "remote", "flexible", "autonomy", "asynchronous", "work-life balance",
            "35 hour", "part-time salaried", "four-day week",
        ],
    },
}

TIER_A = [k for k, v in FAMILIES.items() if v["tier"] == "A"]

# --------------------------------------------------------------------------
# Employer-industry universe used by employer discovery.
# --------------------------------------------------------------------------
EMPLOYER_INDUSTRIES = [
    "film studio", "television studio", "streaming service", "production company",
    "independent film company", "production services company", "post-production house",
    "animation studio", "vfx studio", "advertising production company",
    "creative agency", "talent agency", "management company", "casting company",
    "entertainment technology company", "ai media startup", "generative video company",
    "virtual production company", "entertainment research company",
    "film financing company", "distributor", "documentary company",
    "commercial production company", "branded entertainment studio",
    "media nonprofit", "film festival", "public media", "podcast studio",
]

# --------------------------------------------------------------------------
# Query expansion. Cross product of concept pairs + title/location templates.
# --------------------------------------------------------------------------
CONCEPT_PAIRS = [
    "film development", "film coordinator", "television development",
    "production planning", "physical production", "creative production",
    "entertainment research", "studio research", "script development",
    "content development", "AI video", "AI creative", "generative media",
    "creative researcher", "content research", "remote researcher",
    "remote writer", "remote coordinator", "production finance",
    "production operations", "studio operations", "development slate",
    "unscripted development", "documentary research", "archival research",
    "creative technology", "virtual production", "talent development",
]

LOCATION_TERMS = [
    "New York", "NYC", "New York NY", "remote US", "remote New York", "hybrid NYC",
]

ATS_SITE_TERMS = [
    "boards.greenhouse.io", "job-boards.greenhouse.io", "jobs.lever.co",
    "jobs.ashbyhq.com", "apply.workable.com", "jobs.smartrecruiters.com",
    "jobs.jobvite.com", "careers.icims.com", "bamboohr.com/careers",
    "applytojob.com", "teamtailor.com", "recruitee.com", "breezy.hr",
    "comeet.com", "ats.rippling.com", "myworkdayjobs.com", "pinpointhq.com",
]

# --------------------------------------------------------------------------
# Exclusions. A hit here does not auto-reject; it applies a penalty and, for
# HARD_EXCLUDE, drops the job unless lifestyle signals are unusually strong.
# --------------------------------------------------------------------------
LOW_PRIORITY_TITLE_PATTERNS = [
    r"\bfp&a\b", r"\bfinancial analyst\b", r"\baccountant\b", r"\baccounting\b",
    r"\brevenue operations\b", r"\brevops\b", r"\bbanking\b", r"\bcorporate strategy\b",
    r"\bconsultant\b", r"\bconsulting\b", r"\bsales\b", r"\baccount executive\b",
    r"\baccount manager\b", r"\bcustomer success\b", r"\bpaid social\b",
    r"\bperformance marketing\b", r"\bgrowth marketing\b", r"\bsocial media manager\b",
    r"\bmarketing operations\b", r"\bad operations\b", r"\bad ops\b",
    r"\bbusiness intelligence\b", r"\bdata analyst\b", r"\bbusiness analyst\b",
    r"\bcontroller\b", r"\bbookkeep", r"\bunderwrit", r"\bcredit analyst\b",
    r"\brecruiter\b", r"\bsdr\b", r"\bbdr\b", r"\bteller\b",
    # Not on any of the candidate's lists, and close to the excluded fields.
    r"\bhuman resources\b", r"\bhr\b", r"\bbenefits\b", r"\bpayroll\b",
    r"\bclinical\b", r"\bmedical\b", r"\bpatient\b", r"\bit support\b",
    r"\bhelp ?desk\b", r"\bcustomer support\b", r"\btechnical support\b",
    r"\bsupport specialist\b", r"\btalent acquisition\b",
    r"\bmarketing ops\b", r"\binfluencer\b", r"\bugc\b", r"\bcreator partnerships?\b",
    r"\bsocial media (?:coordinator|specialist|associate)\b",
    # Generic clerical work: steady, but the brief asks for work interesting
    # enough not to be mind-numbing, and none of these appear on its lists.
    r"\blegal (?:department )?assistant\b", r"\bdata entry\b",
    r"^finance (?:associate|assistant|analyst|coordinator)\b",
    r"\bperformance creative\b", r"\bpaid (?:ads|media|social|search)\b",
    r"\b(?:creator|customer|client) success\b", r"\bpeer tutor\b", r"\bintern\b",
    r"\bfinancial planning\b", r"\bhris\b", r"\bpeople (?:data|operations|ops)\b",
    r"\bbusiness development\b", r"\bdevelopment representative\b", r"\bgtm\b",
    r"\bgo[- ]to[- ]market\b", r"\bcash applications?\b",
    r"\baccounts (?:payable|receivable)\b", r"\bbilling\b", r"\bcompliance\b", r"\btiktok\b",
    r"^(?!.*production).*\bfinance\b", r"\binvestments?\b", r"\bwealth\b", r"\bm&a\b", r"\bmergers\b",
    r"\bcro\b", r"\bconversion rate\b", r"\btax\b", r"\bprocure", r"\baccount coordinator\b",
    r"\bjourneyman\b", r"\binstallation\b", r"\btechnician\b",
    # Client-service and booking desks: constant client interaction (a brief red flag).
    r"\bbooking (?:coordinat\w*|assistant|specialist|agent)\b", r"\breservations?\b", r"\bvacation\b",
    r"\b(?:customer|client) (?:service|care)\b", r"\btravel (?:booking|specialist|coordinator|agent)\b",
    r"\bcustomer travel\b",
    r"^(?!.*(?:editor|editorial|writer|producer|journalis|film|production|research)).*\btravel\b",
    # Classroom support is a full school day on your feet; coaching is a sport.
    r"\bteaching assistant\b", r"\bparaprofessional\b", r"/para\b", r"\bassistant coach\b",
    r"\bamazon (?:us|marketplace|ads|retail)\b", r"\bmarketplace\b",
]

HARD_EXCLUDE_TITLE_PATTERNS = [
    # A theatre's "House Manager" runs front of house for a show: shift work, not seniority.
    r"(?<!(?<!of )\bhouse )\bmanager\b", r"\bdirector\b", r"\bhead of\b", r"\bvp\b", r"\bvice president\b",
    r"\bprincipal\b", r"\bstaff engineer\b", r"\bchief\b", r"\blead\b(?!s? generation)",
    r"\bsenior\b", r"\bsr\.?\b", r"\bexecutive director\b",
    # Credentialed or technical professions the candidate has no path into
    # within weeks, however "research"-sounding the title.
    r"\bengineer\b", r"\bscientist\b", r"\bpost-?doc", r"\bdeveloper\b",
    r"\bcontroller\b", r"\battorney\b", r"\bcounsel\b", r"\bparalegal\b",
    # placeholder postings employers leave live by mistake
    r"\(test\)|\btest (?:posting|job|requisition)\b|\bdo not apply\b",
    r"\bphysician\b", r"\bnurse\b", r"\bpharmac", r"\btherapist\b",
    r"\bathletic trainer\b", r"\bsocial worker\b", r"\bdietitian\b", r"\bpsychologist\b",
    r"\bteacher\b", r"\bintervention specialist\b", r"\b(?:learning|reading|literacy|math) specialist\b",
    r"\bquantitative researcher\b", r"^researcher, ", r"\bmember of technical staff\b", r"\bforward deployed\b",
    r"\bstaff ux\b", r"\bsecurity operations\b", r"\blanguage specialist\b", r"\bregulatory\b", r"\bclinical research associate\b",
    r"\bit security\b", r"\bcyber ?security\b", r"\bsecurity (?:specialist|analyst|engineer)\b",
    # Evergreen resume collections, not openings.
    r"\btalent (?:pipeline|community|network|pool)\b", r"\bjoin our\b", r"\bgeneral application\b",
    r"\bresume drop\b", r"\bfuture opportunities\b",
    # A language the candidate's profile doesn't list.
    r"\bbilingual\b|\((?:[a-z ]*\b)?(?:portuguese|spanish|french|german|italian|japanese|korean|"
    r"mandarin|chinese|cantonese|arabic|hindi|russian|turkish|polish|dutch|vietnamese)\b|"
    r"^(?:portuguese|spanish|french|german|italian|japanese|korean|mandarin|chinese|arabic|hindi|russian)\b",
]

# The candidate's explicit no's (2026-12-17): work centred on accounting,
# reconciliation, billing or financial analysis, and the close neighbours of the
# current job; quota-driven sales; professional video editing as a core duty.
# Each costs 30, enough to rule the job out.
CANDIDATE_EXCLUDED_TITLE_PATTERNS = [
    r"\baccount(?:ing|ant)\b", r"\bbookkeep", r"\breconcil", r"\bbilling\b",
    r"\baccounts (?:payable|receivable)\b", r"\bcash applications?\b", r"\bpayments? (?:coordinator|specialist|assistant|associate|analyst|processor)\b",
    r"\bfinancial (?:analyst|analysis|planning|reporting)\b", r"\bfp&a\b",
    # Forecasting and merchandise planning: spreadsheet number work like the current job.
    r"\bforecast\w*", r"\b(?:demand|merchandise|inventory|allocation|supply) (?:planner|planning|analyst)\b",
    r"\b(?:associate|assistant) planner\b",
    r"\bfinance\b", r"\bbudget (?:coordinator|analyst|assistant)\b", r"\btax\b", r"\bpayroll\b", r"\bcontroller\b",
    r"\brevenue (?:operations|ops|analyst)\b", r"\brevops\b", r"\bad (?:operations|ops|sales|traffic)\b",
    r"\bspec adherence\b", r"\bbanking\b", r"\bcredit analyst\b", r"\bunderwrit", r"\binvestments?\b",
    r"\bbusiness intelligence\b", r"\breporting analyst\b", r"\bdata analyst\b",
    r"\bsales\b", r"\baccount executive\b", r"\b(?:account|business|sales) development representative\b",
    r"\bsdr\b", r"\bbdr\b", r"\bquota\b",
    r"\bvideo\b.*\beditor\b", r"\beditor\b.*\bvideo\b", r"\bvideo editing\b", r"\bpost[- ]production editor\b",
    r"\beditor\s*/\s*(?:producer|animator)\b",
    # Fraud, risk, collections, trading and pricing: financial analysis under other names.
    r"\bfraud\b", r"\brisk (?:management|analyst|support)\b", r"\bcollections (?:and|associate|specialist|coordinator|analyst)\b",
    r"\btrading\b", r"\bpricing analyst\b", r"\binvestor relations\b",
    r"\bvideo specialist\b", r"\bretoucher\b",
    # School deans handle student discipline; jobs in a dean's office are fine.
    r"\bdean\b(?!['’]s| of .{0,30}office)(?<!to the dean)",
]

# Postings that ask for a track record of making videos: professional video
# production as a core duty, which the candidate has ruled out.
VIDEO_CORE_PATTERN = (r"experience (?:with |in )?(?:producing|shooting|filming|editing|creating)"
                      r"[^.]{0,40}\bvideos?\b")

HARD_EXCLUDE_BODY_PATTERNS = [
    # Work that needs a native sign-language signer.
    r"native (?:speakers?|signers?) of (?:the following )?sign languages?",
    r"sign language talents? \(.{0,30}native",
    r"unpaid internship", r"this is an unpaid", r"must be currently enrolled",
    r"currently enrolled (?:as|in) a (?:full[- ]time )?(?:student|degree)",
    r"rising (?:junior|senior)", r"for academic credit",
    r"commission[- ]only", r"100% commission", r"1099 only", r"independent contractor only",
    r"\b(?:aggressive|monthly|weekly|daily) (?:sales )?(?:quotas?|targets)\b", r"\bquota[- ]carrying\b",
]

# --------------------------------------------------------------------------
# Red flags -> (weight, human label). Weight is subtracted from workload score.
# --------------------------------------------------------------------------
RED_FLAGS: dict[str, tuple[float, str]] = {
    # Sleep is the candidate's priority #2 (health, appearance, energy).
    r"\bovernight\b|\bgraveyard shift\b|\bnight shift\b|\bthird shift\b|\b(?:1[0-2]|[1-9]):\d\d\s?(?:pm|p\.m\.)\s*[-–to]+\s*(?:[1-7]):\d\d\s?(?:am|a\.m\.)|"
    r"\b(?:[1-4]):\d\d\s?(?:am|a\.m\.)": (6.0, "overnight or pre-dawn shift"),
    # "Low emotional carryover" is an explicit constraint.
    # "domestic violence victim status" is New York EEO boilerplate, not the work.
    r"(?<!victim of )(?<!victims of )\bdomestic violence\b(?! victim status)(?!/victim)|\btrauma\b|\bcrisis (?:intervention|line|response|counsel)|"
    r"\bsurvivors? of\b|\bcaseloads? of (?:clients|participants|families|survivors|patients|youth|individuals)\b|\bcase management\b|\bchild welfare\b|"
    r"\bsuicid|\bsubstance (?:use|abuse)\b|\bhomeless(?:ness)? services\b":
        (4.0, "emotionally heavy subject matter (carryover risk)"),
    r"\bnights and weekends\b|\bnights/weekends\b|\bevenings and weekends\b": (5.0, "nights and weekends required"),
    r"\bweekend(s)? (?:work|availability|shifts?|required)\b": (4.0, "weekend work"),
    r"\bovertime\b(?!\s*(?:is|are)?\s*(?:not|rarely))": (3.0, "overtime expected"),
    r"\bon[- ]call\b": (4.0, "on-call expectations"),
    r"\b(?:50|55|60|70)\+?\s*(?:hours|hrs)\b": (6.0, "50+ hour weeks referenced"),
    r"\b24/7\b|\baround the clock\b|\balways[- ](?:on|available)\b|\bavailable at all times\b": (5.0, "24/7 availability"),
    r"\btravel\b[^.]{0,40}\b(?:25|30|40|50)\s*%": (3.0, "travel 25%+"),
    r"\bhigh[- ]volume\b": (2.0, "high volume workload"),
    r"\bquota\b|\bcommission\b": (4.0, "quota/commission-driven"),
    r"\bmust thrive under pressure\b|\bthrives? under pressure\b": (2.5, "'thrive under pressure'"),
    r"\bwear(?:s|ing)? many hats\b": (2.0, "'wear many hats'"),
    r"\brespond(?:s|ing)? to breaking news\b|\bbreaking news (?:shifts?|coverage as needed|when needed)\b": (4.0, "breaking-news availability"),
    r"\btight deadlines\b|\baggressive deadlines\b": (2.0, "tight deadlines"),
    r"\burgent deliverables\b|\bfire drills\b": (2.0, "urgent deliverables"),
    r"\brotating shifts?\b|\bshift work\b": (4.0, "rotating shifts"),
    r"\bunpredictable (?:schedule|hours)\b|\bhours (?:may )?vary\b": (3.5, "unpredictable schedule"),
    r"\bpersonal assistant\b|\bpersonal errands\b|\bhousehold\b": (5.0, "personal-assistant duties"),
    r"\bmanage(?:s|ing)? (?:complex |busy )?calendars?\b": (2.5, "heavy calendar management"),
    r"\bexpense reports?\b.{0,40}\bcalendar\b": (2.0, "executive support core duty"),
    r"\bfast[- ]paced\b": (1.0, "'fast-paced'"),
    r"\bscrappy\b|\bhustle\b|\broll up your sleeves\b": (1.5, "startup intensity language"),
    r"\bset\b.{0,25}\blong days\b|\b12[- ]hour days\b": (6.0, "long shoot days"),
    r"\bproduction crunch\b|\bcrunch\b": (3.0, "crunch periods"),
    r"\bclient[- ]facing\b.{0,40}\b(?:constant|daily|round)": (2.0, "constant client interaction"),
}

# Positive lifestyle markers -> bonus to workload/acting scores.
GREEN_FLAGS: dict[str, tuple[float, str]] = {
    r"\b(?:30|32|35)\s*(?:hours|hrs)\s*(?:per|a|/)\s*week\b": (5.0, "explicit 30-35h week"),
    r"\bfour[- ]day (?:work )?week\b|\b4[- ]day week\b": (5.0, "4-day week"),
    r"\bflexible (?:schedule|hours|working hours)\b": (3.0, "flexible schedule"),
    r"\bwork[- ]life balance\b": (2.0, "work-life balance stated"),
    r"\bfully remote\b|\b100% remote\b|\bremote[- ]first\b": (3.0, "fully remote"),
    r"\basynchronous\b|\basync[- ]first\b": (2.5, "async culture"),
    r"\bno (?:nights|weekends)\b": (3.0, "no nights/weekends"),
    r"\bunlimited (?:pto|vacation)\b": (1.0, "generous PTO"),
    r"\bhybrid\b.{0,30}\b(?:2|two|3|three) days\b": (2.0, "defined hybrid days"),
    r"\bself[- ]directed\b|\bhigh autonomy\b|\bown your schedule\b": (2.5, "autonomy"),
    r"\bpart[- ]time\b.{0,30}\bsalaried\b": (2.0, "part-time salaried"),
    r"\b35[- ]hour work ?week\b": (5.0, "35-hour week"),
}

EXPERIENCE_RE = re.compile(
    r"(\d{1,2})\s*(?:\+|plus)?\s*(?:-|–|to)?\s*(\d{1,2})?\s*\+?\s*years?"
    r"(?:\s+of)?(?:\s+(?:relevant|related|professional|progressive|industry))?\s+experience",
    re.I,
)

SALARY_RE = re.compile(
    r"\$\s*(\d{2,3})(?:,(\d{3}))?(?:\s*[kK])?\s*(?:-|–|to)\s*\$?\s*(\d{2,3})(?:,(\d{3}))?(?:\s*[kK])?",
)
SALARY_SINGLE_RE = re.compile(r"\$\s*(\d{2,3}),(\d{3})")
HOURLY_RE = re.compile(r"\$\s*(\d{1,3}(?:\.\d{1,2})?)\s*(?:-|–|to|and)?\s*\$?\s*(\d{1,3}(?:\.\d{1,2})?)?\s*(?:/\s*)?(?:per hour|/\s*h(?:ou)?r|an hour|hourly)", re.I)

CLOSED_PATTERNS = [
    r"no longer accepting applications",
    r"this (?:job|position|posting|role|job ad|opening) (?:is|has been|has) (?:now )?(?:closed|filled|expired|removed)",
    r"sorry,? this job has expired",
    r"position (?:has been )?filled",
    r"job (?:ad )?(?:has )?(?:expired|is no longer available|no longer available|not found)",
    r"(?:posting|job|position) (?:is )?no longer (?:active|available|open)",
    r"we are no longer accepting",
    r"applications (?:are|have) (?:now )?closed",
    # a bare "404" would match street numbers ("1404 Broadway"), so require context
    r"\b(?:error\s*404|404\s*(?:error|not found|page not found))\b",
    r"page not found",
    r"this position is no longer open",
    r"oops.{0,20}(?:can.t find|doesn.t exist)",
]


def load_learned_titles() -> list[str]:
    if LEARNED_PATH.exists():
        try:
            return json.loads(LEARNED_PATH.read_text())
        except json.JSONDecodeError:
            return []
    return []


def save_learned_titles(titles: list[str]) -> None:
    LEARNED_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEARNED_PATH.write_text(json.dumps(sorted(set(titles)), indent=2))


def all_titles(include_learned: bool = True) -> list[str]:
    out: list[str] = []
    for fam in FAMILIES.values():
        out.extend(fam["titles"])
    if include_learned:
        out.extend(load_learned_titles())
    return sorted(set(out))


_TOKEN_RE = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    return _TOKEN_RE.findall((text or "").lower())


def _phrase_hit(phrase: str, tokens: list[str], token_set: set[str]) -> float:
    """Score a taxonomy phrase against a title's tokens.

    Exact adjacent match scores highest, but "Coordinator, Development" must
    also match the taxonomy entry "development coordinator", so an unordered
    full-token match still counts.
    """
    words = _TOKEN_RE.findall(phrase)
    if not words:
        return 0.0
    joined = " ".join(tokens)
    if " ".join(words) in joined:
        return 3.0 + len(words) * 0.6
    if all(w in token_set for w in words):
        return 2.2 + len(words) * 0.5
    return 0.0


def family_for_title(title: str, description: str = "") -> str:
    """Best-guess family for a posting, by title match then keyword density."""
    tokens = _tokens(title)
    token_set = set(tokens)
    blob_tokens = set(_tokens((title or "") + " " + (description or "")[:8000]))
    blob = " " + " ".join(_tokens((title or "") + " " + (description or "")[:8000])) + " "

    best, best_score = "freedom_professional", 0.0
    for name, fam in FAMILIES.items():
        score = 0.0
        for ttl in fam["titles"]:
            score += _phrase_hit(ttl, tokens, token_set)
        for kw in fam["keywords"]:
            kw_words = _TOKEN_RE.findall(kw)
            if len(kw_words) == 1:
                score += 0.6 if kw_words[0] in blob_tokens else 0.0
            elif " " + " ".join(kw_words) + " " in blob:
                score += 0.8
        if score > best_score:
            best, best_score = name, score
    return best
