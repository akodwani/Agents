"""Field normalisation and conservative inference from posting text.

Everything here is explicit about confidence. An inferred 35-hour week is
never recorded as KNOWN.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

from .config.taxonomy import (
    EXPERIENCE_RE, GREEN_FLAGS, HOURLY_RE, RED_FLAGS, SALARY_RE,
    SALARY_SINGLE_RE, FAMILIES, family_for_title,
)

WS = re.compile(r"\s+")


def clean(text: str | None) -> str:
    return WS.sub(" ", (text or "")).strip()


def norm_title(title: str) -> str:
    t = (title or "").lower()
    t = re.sub(r"\(.*?\)", " ", t)
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\b(i{1,3}|iv|v|jr|sr|1|2|3)\b", " ", t)
    stop = {"the", "a", "an", "of", "and", "for", "to", "at", "in", "&"}
    words = [w for w in t.split() if w not in stop]
    return " ".join(words)


def norm_company(name: str) -> str:
    n = (name or "").lower()
    n = re.sub(r"[^a-z0-9 ]+", " ", n)
    n = re.sub(r"\b(inc|llc|ltd|lp|plc|corp|corporation|co|company|group|studios?|media|"
               r"entertainment|productions?|pictures|films?|networks?|holdings|"
               r"international|worldwide|the)\b", " ", n)
    return WS.sub(" ", n).strip()


def norm_location(loc: str) -> str:
    l = (loc or "").lower()
    if not l:
        return "unknown"
    if re.search(r"\bremote\b|\banywhere\b|\bwork from home\b", l) and not re.search(r"hybrid", l):
        return "remote"
    if re.search(r"\bnew york\b|\bnyc\b|\bmanhattan\b|\bbrooklyn\b|\bny, ny\b|\bnew york, ny\b", l):
        return "new york, ny"
    return WS.sub(" ", re.sub(r"[^a-z0-9, ]+", " ", l)).strip()


def content_hash(*parts: str) -> str:
    return hashlib.sha256("||".join(clean(p) for p in parts).encode()).hexdigest()[:32]


# ---------------------------------------------------------------- remote ---
def detect_remote(location: str, blob: str) -> str:
    l, b = (location or "").lower(), (blob or "").lower()[:6000]
    text = l + " " + b
    hybrid = re.search(r"\bhybrid\b|\b(?:2|3|two|three) days (?:per week )?in (?:the )?office\b", text)
    fully = re.search(r"\bfully remote\b|\b100% remote\b|\bremote[- ]first\b|\bwork from anywhere\b", text)
    remote_word = re.search(r"\bremote\b|\btelecommut", text)
    onsite = re.search(r"\bon[- ]?site\b|\bin[- ]office\b|\b5 days (?:a|per) week in\b|\bin[- ]person\b", text)
    if fully and not hybrid:
        return "remote"
    if hybrid:
        return "hybrid"
    if remote_word and not onsite:
        return "remote"
    if onsite or l.strip():
        return "onsite"
    return "unknown"


def remote_employable_from_ny(blob: str) -> bool | None:
    """None = unknown. False = posting restricts remote work to other states."""
    b = (blob or "").lower()
    if re.search(r"\b(?:new york|ny)\b", b) and re.search(r"remote", b):
        return True
    m = re.search(r"remote[^.]{0,120}?(?:residents? of|located in|based in|eligible in)\s*([^.]{0,160})", b)
    if m:
        states = m.group(1)
        return bool(re.search(r"\bnew york\b|\bny\b|\ball (?:50 )?states\b|\banywhere in the u", states))
    return None


_NYC_LOC = re.compile(r"\b(new york|nyc|brooklyn|queens|manhattan|bronx|staten island|"
                      r"long island city|ny,? ny|ny \d{5}|new york,? ny)\b", re.I)
_US_REMOTE = re.compile(r"\b(us|u\.s\.|usa|united states|north america|nationwide|"
                        r"anywhere in the (?:us|u\.s\.|united states))\b", re.I)
_FOREIGN = re.compile(
    r"\b(canada|toronto|vancouver|montreal|mexico|brazil|argentina|colombia|uk|united kingdom|"
    r"england|london|ireland|dublin|france|paris|germany|berlin|munich|netherlands|amsterdam|"
    r"spain|madrid|barcelona|portugal|lisbon|italy|poland|warsaw|romania|sweden|stockholm|"
    r"denmark|norway|finland|switzerland|zurich|austria|czech|ukraine|israel|tel aviv|uae|dubai|"
    r"india|bangalore|bengaluru|mumbai|delhi|hyderabad|pakistan|philippines|manila|singapore|"
    r"japan|tokyo|korea|seoul|china|shanghai|beijing|hong kong|taiwan|australia|sydney|"
    r"melbourne|new zealand|south africa|nigeria|kenya|emea|apac|latam|europe|"
    r"saudi|saudi arabia|riyadh|egypt|cairo|morocco|jordan|qatar|doha|kuwait|bahrain|oman|"
    r"turkey|istanbul|greece|athens|belgium|brussels|hungary|budapest|serbia|croatia|"
    r"bulgaria|estonia|latvia|lithuania|vietnam|indonesia|jakarta|malaysia|thailand|"
    r"bangkok|sri lanka|bangladesh|nepal|ghana|chile|peru|uruguay|costa rica|guatemala|"
    r"puerto rico)\b", re.I)


_US_STATE_OR_CITY = re.compile(
    r"\b(alabama|alaska|arizona|arkansas|california|colorado|connecticut|delaware|florida|georgia|"
    r"hawaii|idaho|illinois|indiana|iowa|kansas|kentucky|louisiana|maine|maryland|massachusetts|"
    r"michigan|minnesota|mississippi|missouri|montana|nebraska|nevada|new hampshire|new jersey|"
    r"new mexico|north carolina|north dakota|ohio|oklahoma|oregon|pennsylvania|rhode island|"
    r"south carolina|south dakota|tennessee|texas|utah|vermont|virginia|washington|west virginia|"
    r"wisconsin|wyoming|boston|chicago|los angeles|san francisco|seattle|austin|denver|atlanta|miami)\b",
    re.I)


def location_scope(location: str, remote_status: str) -> tuple[bool, str]:
    """Is this job doable while living in New York City?

    A posting can list several places ("Boston; Washington (Remote)"): it is
    in scope if any one of them is."""
    parts = [x.strip() for x in re.split(r"[;|]|\bor\b", location or "") if x.strip()]
    if len(parts) > 1:
        verdicts = [_one_location(x, remote_status if i == 0 else "") for i, x in enumerate(parts)]
        for ok, why in verdicts:
            if ok:
                return ok, why
        return verdicts[0]
    return _one_location(location, remote_status)


_NYC_PLACES = {
    "new york", "new york city", "nyc", "ny", "manhattan", "brooklyn", "queens", "bronx", "the bronx",
    "staten island", "long island city", "lic", "flushing", "astoria", "jamaica", "harlem", "bayside",
    "williamsburg", "dumbo", "midtown", "soho", "chelsea", "tribeca", "hudson yards", "bushwick",
    "greenpoint", "sunset park", "red hook", "college point", "fresh meadows", "forest hills",
    "jackson heights", "ridgewood", "st. george", "financial district", "downtown brooklyn",
    "union square", "flatiron", "noho", "nomad", "east harlem", "washington heights", "inwood",
    "new york, ny", "united states", "usa", "us"}


def _nyc_city(loc: str) -> bool | None:
    """True if the place named first is in New York City; False if it names another
    town in New York State ("Glen Cove, New York"); None if it can't tell."""
    parts = [re.sub(r"^(?:hybrid|remote|onsite|on-site|in[- ]office)\s*[:\-–]\s*", "", x.strip().lower())
             for x in loc.split(",")]
    parts = [x for x in parts if x and not re.match(r"^\d", x)]   # skip street addresses
    if not parts:
        return None
    first = re.sub(r"\s*\(.*?\)|\s*-\s*multiple.*$", "", parts[0]).strip()
    first = re.sub(r"^(?:us|usa|united states)\s+", "", first)
    if first in _NYC_PLACES or first.endswith("new york") or first.startswith("new york"):
        return True
    states = {"new york", "ny"}
    if len(parts) > 1 and parts[1].split(" ")[0] in {"ny", "new"} and parts[1].rstrip(" 0123456789") in states | {"new york"}:
        return False          # "<another town>, NY"
    return None


def _one_location(location: str, remote_status: str) -> tuple[bool, str]:
    """Is this job doable while living in New York City?

    In scope: anything located in NYC (on-site, hybrid or remote), or remote
    work whose scope is the US (or unstated). Out of scope: on-site or hybrid
    work elsewhere, and remote work scoped to another country."""
    loc = (location or "").strip()
    if not loc or loc.upper() == "UNKNOWN":
        return True, "location not stated"
    if _NYC_LOC.search(loc):
        city = _nyc_city(loc)
        if city is False and not re.search(r"\bremote\b|\banywhere\b", loc, re.I):
            return False, f"in New York State but outside New York City ({loc[:60]})"
        return True, "New York City"
    loc_says_remote = re.search(r"\bremote\b|\banywhere\b|\bdistributed\b", loc, re.I)
    if remote_status == "remote" and not loc_says_remote:
        # Only the description mentions remote work; the location field names
        # another city. Trust the field: "remote-friendly" often means "hybrid
        # from that office".
        return False, f"based in {loc[:60]}; remote only mentioned in the text"
    if loc_says_remote:
        if _FOREIGN.search(loc) and not _US_REMOTE.search(loc):
            return False, f"remote, but scoped outside the US ({loc[:60]})"
        # "Washington, United States (Remote)" is remote within one state.
        if _US_STATE_OR_CITY.search(loc):
            return False, f"remote only within another state ({loc[:60]})"
        return True, "US remote" if _US_REMOTE.search(loc) else "remote (scope not stated)"
    return False, f"not in New York City and not remote ({loc[:60]})"


_ABOUT = re.compile(r"\b(?i:about (?:us|the company))\s*:?\s*([A-Z][\w&'.-]*(?:\s+[A-Z][\w&'.-]*){0,3})\s+(?:is|are|was)\b")
_GENERIC_WORDS = {"inc", "llc", "the", "group", "company", "co", "and", "travel", "media", "studio", "studios"}


def identity_mismatch(company: str, description: str) -> str | None:
    """The company a posting's "About us" describes, when it isn't the board's owner.

    A board that posts jobs for a differently named company may be a recruiter,
    a reseller of leads, or worse; either way the applicant should know who the
    employer is before applying."""
    m = _ABOUT.search(description or "")
    if not m:
        return None
    named = m.group(1).strip()
    a = {t for t in re.findall(r"[a-z0-9]+", (company or "").lower()) if t not in _GENERIC_WORDS and len(t) > 2}
    b = {t for t in re.findall(r"[a-z0-9]+", named.lower()) if t not in _GENERIC_WORDS and len(t) > 2}
    if not a or not b or a & b:
        return None
    # "About Us: Our team is..." names no company at all.
    if named.lower().split()[0] in {"our", "we", "this", "it", "you", "at"}:
        return None
    return named


# ---------------------------------------------------------------- salary ---
def parse_salary(blob: str) -> tuple[int | None, int | None, str]:
    b = blob or ""
    # Hourly first: "$30 - $40 per hour" would otherwise be read as $30K-$40K.
    m = HOURLY_RE.search(b)
    if m:
        lo_h = float(m.group(1))
        hi_h = float(m.group(2)) if m.group(2) else lo_h
        if 12 <= lo_h <= 200:
            return int(lo_h * 2080), int(hi_h * 2080), clean(m.group(0)) + " (annualised @2080h)"
    m = SALARY_RE.search(b)
    if m:
        lo = _money(m.group(1), m.group(2))
        hi = _money(m.group(3), m.group(4))
        if lo and hi and lo <= hi and lo >= 20_000:
            return lo, hi, clean(m.group(0))
    m = HOURLY_RE.search(b)
    if m:
        lo = float(m.group(1))
        hi = float(m.group(2)) if m.group(2) else lo
        if 12 <= lo <= 200:
            return int(lo * 2080), int(hi * 2080), clean(m.group(0)) + " (annualised @2080h)"
    hits = [_money(g1, g2) for g1, g2 in SALARY_SINGLE_RE.findall(b)]
    hits = [h for h in hits if h and 20_000 <= h <= 400_000]
    if hits:
        return min(hits), max(hits), f"${min(hits):,}" + (f" - ${max(hits):,}" if max(hits) != min(hits) else "")
    return None, None, "UNKNOWN"


def _money(g1: str, g2: str | None) -> int | None:
    if not g1:
        return None
    n = int(g1)
    if g2:
        return n * 1000 + int(g2)
    return n * 1000 if n < 500 else n


# ------------------------------------------------------------ experience ---
def parse_experience(blob: str) -> tuple[float | None, str]:
    best: float | None = None
    raw = "UNKNOWN"
    for m in EXPERIENCE_RE.finditer(blob or ""):
        lo = float(m.group(1))
        if lo > 25:
            continue
        if best is None or lo < best:
            best, raw = lo, clean(m.group(0))
    if best is None and re.search(r"\bentry[- ]level\b|\bno experience (?:required|necessary)\b|\b0-1 years?\b",
                                  (blob or "").lower()):
        return 0.0, "entry-level"
    return best, raw


# ----------------------------------------------------------------- flags ---
def scan_flags(blob: str) -> tuple[list[str], float, list[str], float]:
    b = (blob or "").lower()
    reds, red_w, greens, green_w = [], 0.0, [], 0.0
    for pat, (w, label) in RED_FLAGS.items():
        if re.search(pat, b):
            reds.append(label)
            red_w += w
    for pat, (w, label) in GREEN_FLAGS.items():
        if re.search(pat, b):
            greens.append(label)
            green_w += w
    return reds, red_w, greens, green_w


# ----------------------------------------------------------------- hours ---
# Base weekly-hour priors by family + employer type. Deliberately conservative.
FAMILY_HOUR_PRIOR = {
    "entertainment_development": (40, 48),
    "physical_production": (44, 54),
    "ai_creative_production": (40, 48),
    "research_writing": (38, 42),
    "content_media": (40, 45),
    "freedom_professional": (37, 42),
    "creative_bridge": (40, 46),      # office days plus occasional long shoot days
    "steady_support": (35, 38),       # shift-based, scheduled in advance
}

LOW_DRAIN_EMPLOYER_HINTS = re.compile(
    r"\b(?:university|college|museum|library|foundation|nonprofit|non-profit|"
    r"public media|institute|archive|association|society|government|city of|state of)\b", re.I)

SET_WORK_RE = re.compile(
    r"\\b(?:on set|on-set|call sheet|call time|shoot day|principal photography|"
    r"location scout|crew call|wrap|day player|film set|production office on location)\\b", re.I)

HIGH_DRAIN_EMPLOYER_HINTS = re.compile(
    r"\b(?:agency|startup|seed[- ]stage|series a|hedge fund|trading|consultanc)\b", re.I)


@dataclass
class HoursEstimate:
    low: int
    high: int
    confidence: str          # KNOWN | LIKELY | UNCERTAIN
    basis: list[str] = field(default_factory=list)

    @property
    def text(self) -> str:
        return f"{self.low}-{self.high} h/wk" if self.low != self.high else f"{self.low} h/wk"

    @property
    def midpoint(self) -> float:
        return (self.low + self.high) / 2


def estimate_hours(title: str, company: str, blob: str, family: str,
                   employment_type: str = "") -> HoursEstimate:
    b = (blob or "").lower()
    basis: list[str] = []

    m = re.search(r"\b(\d{2})(?:\s*(?:-|–|to)\s*(\d{2}))?\s*(?:hours|hrs)\s*(?:(?:per|a|/|each)\s*week\b|weekly\b)", b)
    if m:
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
        return HoursEstimate(lo, hi, "KNOWN", ["explicit hours in posting"])
    if re.search(r"\b35[- ]hour work ?week\b", b):
        return HoursEstimate(35, 35, "KNOWN", ["explicit 35-hour work week"])
    if re.search(r"\bfour[- ]day (?:work )?week\b|\b4[- ]day (?:work )?week\b", b):
        return HoursEstimate(32, 36, "KNOWN", ["four-day week stated"])

    lo, hi = FAMILY_HOUR_PRIOR.get(family, (40, 45))
    basis.append(f"{family} prior")

    if family == "physical_production" and not SET_WORK_RE.search(b):
        # Office-based production coordination (network marketing, post ops,
        # brand studios) is a very different job from working on set.
        lo, hi = 41, 48
        basis[-1] = "physical_production prior, office-based (no on-set language)"

    if employment_type == "part_time":
        lo, hi = min(lo, 20), min(hi, 30)
        basis.append("part-time")

    if re.search(r"\bnon[- ]exempt\b|\bhourly\b|\bovertime eligible\b", b):
        lo, hi = lo - 3, hi - 4
        basis.append("non-exempt/hourly (overtime is paid & tracked)")
    if re.search(r"\bexempt\b(?!\s*from)", b):
        hi += 2
        basis.append("exempt (uncapped hours)")

    if LOW_DRAIN_EMPLOYER_HINTS.search(company or "") or LOW_DRAIN_EMPLOYER_HINTS.search(b[:2000]):
        lo, hi = lo - 4, hi - 6
        basis.append("institutional/nonprofit employer")
    if HIGH_DRAIN_EMPLOYER_HINTS.search(company or ""):
        hi += 3
        basis.append("agency/startup employer")

    reds, red_w, greens, green_w = scan_flags(blob)
    if red_w:
        hi += min(12, red_w)
        lo += min(6, red_w / 2)
        basis.append(f"red flags (+{min(12, red_w):.0f}h): {', '.join(reds[:4])}")
    if green_w:
        hi -= min(8, green_w)
        lo -= min(5, green_w / 2)
        basis.append(f"green flags: {', '.join(greens[:4])}")

    if re.search(r"\bset\b|\bon location\b|\bcall time\b|\bshoot days?\b", b) and family == "physical_production":
        lo, hi = lo + 4, hi + 8
        basis.append("on-set / call-time language")

    lo = max(15, int(round(lo)))
    hi = max(lo + 2, int(round(hi)))
    confidence = "LIKELY" if (red_w or green_w or employment_type == "part_time") else "UNCERTAIN"
    return HoursEstimate(lo, hi, confidence, basis)


def drain_estimate(hours: HoursEstimate, red_w: float, family: str) -> str:
    m = hours.midpoint
    if m <= 36 and red_w < 3:
        return "low"
    if m <= 43 and red_w < 7:
        return "moderate"
    if m <= 50:
        return "high"
    return "severe"


_TEMP_TITLE = re.compile(r"\((?:[^)]*\b)?(?:temporary|temp|contract|freelance)\b[^)]*\)|^(?:temporary|temp|freelance)\b", re.I)
_TEMP_STATED = re.compile(
    r"\bthis (?:is|role is|position is|job is) an? (?:[\w-]+,? ){0,4}?(?:contract|temporary|freelance) "
    r"(?:role|position|job|assignment|opportunity)\b(?!.{0,80}\b(?:convert|permanent|perm)\b)", re.I | re.S)
_ENDS = re.compile(r"\b(?:through|until|ending|ends(?: in)?)\s+(?:[A-Z][a-z]+\s*[-\u2013/]\s*)?"
                   r"(January|February|March|April|May|June|July|August|September|October|November|December)"
                   r"\s+(?:\d{1,2},?\s+)?(20\d\d)")
_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"]


def temp_already_over(blob: str, today: tuple[int, int]) -> str:
    """'August 2026' when a temporary job's own stated end has passed, else ''.
    `today` is (year, month)."""
    m = _TEMP_STATED.search(blob or "")
    end = _ENDS.search((blob or "")[m.start():m.end() + 200]) if m else None
    if end and (int(end.group(2)), _MONTHS.index(end.group(1)) + 1) < today:
        return f"{end.group(1)} {end.group(2)}"
    return ""


def employment_type(blob: str, given: str = "", title: str = "") -> str:
    g = (given or "").lower()
    if "part" in g:
        return "part_time"
    if "intern" in g:
        return "internship"
    if "contract" in g or "temp" in g or "freelance" in g:
        return "contract"
    # Job boards tag full-hours temp jobs "Full-time"; the title or a plain
    # statement in the text ("this is a contract role") is more specific.
    if _TEMP_TITLE.search(title or "") or _TEMP_STATED.search(re.sub(r"<[^>]+>|\s+", " ", blob or "")):
        return "contract"
    if "full" in g:
        return "full_time"
    b = (blob or "").lower()
    if re.search(r"\bpart[- ]time\b", b):
        return "part_time"
    # Temp-to-perm ends as a staff job; judge it as one.
    if re.search(r"\btemp(?:orary)?[- ]to[- ](?:perm|permanent|hire)\b", b):
        return "full_time"
    # A "Full-time" label in the posting header outranks a later mention of
    # freelancers or contractors the role will manage.
    if re.search(r"\b(?:freelance|contract|temp|temporary)\b", (title or "").lower()):
        return "contract"   # the title itself says so
    ft = re.search(r"(?<!potential for )(?<!become )\bfull[- ]time\b(?! (?:work |role |position )?in the future)", b[:1500])
    if re.search(r"\binternship\b|\bintern\b(?!al)", b):
        return "internship"
    if ft:
        return "full_time"
    if re.search(r"\bfreelance\b|\b1099\b|\bcontract(?:[- ](?:role|position|style|based|basis))?\b|"
                 r"\bcontractor\b|\btemporary\b|\btemp\b|\bday ?player\b|\bper[- ]diem\b", b):
        return "contract"
    if re.search(r"\bfull[- ]time\b|\bfte\b|\bstaff position\b", b):
        return "full_time"
    return "unknown"


_PRODUCT_DEV = re.compile(r"\bproduct (?:development|developer|design)\b", re.I)
_SCREEN = re.compile(r"\b(film|television|tv|series|script|screenplay|slate|feature|documentar|unscripted)\b", re.I)


_FILM_FAMILIES = {"entertainment_development", "physical_production", "ai_creative_production"}
_FILM_TITLE = re.compile(
    r"\b(develop(?:ment)?|produc(?:er|tion|ing)|script|story|film|tv|television|series|"
    r"casting|post|editor|edit|video|animation|vfx|visual|creative|content|programming|"
    r"acquisitions?|talent|studio|ai|generative|genai|synthetic|media|shoot|set|unit|"
    r"slate|showrunner|writers?'? room|documentar|unscripted|scripted)\b", re.I)
_GENERIC_DEV = re.compile(r"\b(?:professional|learning (?:and|&)|business|workforce|career|"
                          r"program|organi[sz]ational|software|web|leadership|staff|youth|"
                          r"fund|resource|economic|community) development\b", re.I)


_BRIDGE_TITLE = re.compile(
    r"\b(casting|talent|booker|booking|model(?:s|ing)?|showroom|sample|studio|shoot|styl\w*|wardrobe|"
    r"fitting|photo|fashion|lookbook|set|creative production|production)\b", re.I)
_FASHION_CONTEXT = re.compile(r"\b(fashion|apparel|ready[- ]to[- ]wear|lookbooks?|e-?commerce shoots?|campaign shoots?|"
                             r"showroom|accessories|footwear|womenswear|menswear|collections?)\b", re.I)
_RECRUITING_CONTEXT = re.compile(r"\b(candidates?|interviews?|recruit\w*|hiring|onsites?|offer letters?)\b", re.I)


def classify_family(title: str, description: str) -> tuple[str, str, int]:
    fam = family_for_title(title, description)
    # "Talent Coordinator" at a tech company schedules interviews: that is the
    # steady interview-scheduling work the candidate asked for, not casting.
    if re.search(r"\btalent\b", title or "", re.I) and _RECRUITING_CONTEXT.search(description or "") \
            and not re.search(r"\b(casting|model|actor|audition|agency|agent)\b", (title or "") + " " + (description or "")[:1500], re.I):
        fam = "steady_support"
    # Creative-bridge work needs creative words in the title itself; the
    # description's "talent", "model" or "campaign" is not enough.
    elif fam == "creative_bridge" and not _BRIDGE_TITLE.search(title or ""):
        fam = family_for_title(title, "")
        if fam == "creative_bridge":
            fam = "freedom_professional"
    # A production coordinator at a fashion brand runs shoots, casting and
    # samples: that is the creative bridge, not a film crew job.
    if fam == "physical_production" and _FASHION_CONTEXT.search((description or "")[:4000]) \
            and not _SCREEN.search((title or "") + " " + (description or "")[:1500]):
        fam = "creative_bridge"
    # "Product Development Coordinator" at a consumer brand shares words with a
    # development coordinator at a studio, but not the job.
    if (fam == "entertainment_development" and _PRODUCT_DEV.search(title or "")
            and not _SCREEN.search(title or "")):
        fam = "freedom_professional"
    # A film-side family needs evidence in the title itself. Description words
    # alone ("production", "development") turn up in every kind of posting:
    # "Executive Assistant to the President" is not production work, and
    # "Learning and Development" is not story development.
    if fam in _FILM_FAMILIES and (not _FILM_TITLE.search(title or "")
                                  or _GENERIC_DEV.search(title or "")):
        fam = family_for_title(title, "")
        if fam in _FILM_FAMILIES:
            fam = "freedom_professional"
    meta = FAMILIES[fam]
    return fam, meta["film_relevance"], meta["interest"]
