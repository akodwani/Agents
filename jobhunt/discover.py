"""Employer discovery: careers-page resolution and ATS detection.

Given an employer name and (optionally) a website, work out where its jobs
actually live. Order of attempts:

 1. any known/declared careers URL
 2. common careers paths on the employer domain
 3. ATS links found on those pages
 4. sitemap.xml scan for job-shaped URLs
"""

from __future__ import annotations

import re
from urllib.parse import unquote, urljoin, urlparse

from .ats import detect_ats, ADAPTERS
from .extract import links, html_to_text, run_ended
from .fetch import Fetcher

CAREERS_PATHS = [
    "/careers", "/careers/", "/jobs", "/jobs/", "/about/careers", "/company/careers",
    "/join-us", "/work-with-us", "/opportunities", "/careers/open-positions",
    "/about/jobs", "/employment", "/careers/jobs", "/team/careers", "/careers/openings",
]

CAREERS_LINK_RE = re.compile(r"\b(careers?|jobs|join[- ]us|work with us|open (?:roles|positions)|employment|opportunities)\b", re.I)

ATS_HOST_RE = re.compile(
    r"(greenhouse\.io|lever\.co|ashbyhq\.com|workable\.com|smartrecruiters\.com|"
    r"jobvite\.com|icims\.com|bamboohr\.com|applytojob\.com|teamtailor\.com|"
    r"recruitee\.com|breezy\.hr|comeet\.com|rippling\.com|myworkdayjobs\.com|"
    r"pinpointhq\.com|jobs\.gem\.com|paylocity\.com|adp\.com|ultipro\.com|"
    r"successfactors\.com|taleo\.net|jazz\.co)", re.I)


def normalise_site(website: str) -> str:
    if not website:
        return ""
    if not website.startswith("http"):
        website = "https://" + website
    p = urlparse(website)
    return f"{p.scheme}://{p.netloc}"


def find_careers_url(website: str, f: Fetcher) -> tuple[str | None, str]:
    """Return (careers_url, status). Status is ok | unresolved | blocked | error."""
    base = normalise_site(website)
    if not base:
        return None, "unresolved"

    home = f.get(base)
    if home.blocked:
        return None, "blocked"
    if home.ok:
        for href in links(home.text, home.url):
            if urlparse(href).netloc and ATS_HOST_RE.search(href):
                return href, "ok"
        for href in links(home.text, home.url):
            path = urlparse(href).path.lower()
            if CAREERS_LINK_RE.search(path) and urlparse(href).netloc.endswith(urlparse(base).netloc.split(":")[0][-20:]):
                return href, "ok"

    for path in CAREERS_PATHS[:8]:
        r = f.get(urljoin(base, path))
        if r.ok and len(r.text) > 1500:
            return r.final_url or r.url, "ok"
        if r.blocked:
            return None, "blocked"
    return None, "unresolved"


def resolve_ats(careers_url: str, f: Fetcher) -> tuple[str | None, str | None, str | None]:
    """Return (provider, slug, board_url) for a careers page."""
    provider, slug = detect_ats(careers_url or "")
    if provider:
        from .ats import BY_NAME
        return provider, slug, BY_NAME[provider].board_url(slug)

    r = f.get(careers_url)
    if not r.ok:
        return None, None, None

    # Direct ATS links, iframes and embed scripts all show up in the raw HTML.
    for href in links(r.text, r.url):
        provider, slug = detect_ats(href)
        if provider:
            from .ats import BY_NAME
            return provider, slug, BY_NAME[provider].board_url(slug)
    for m in ATS_HOST_RE.finditer(r.text):
        window = r.text[max(0, m.start() - 200): m.end() + 200]
        for cand in re.findall(r"https?://[^\s\"'<>]+", window):
            provider, slug = detect_ats(cand)
            if provider:
                from .ats import BY_NAME
                return provider, slug, BY_NAME[provider].board_url(slug)
    return None, None, None


JOB_URL_RE = re.compile(r"/(?:job|jobs|career|careers|position|posting|opening|vacanc|view)[s]?/[^/]+|^/x/detail/[a-z0-9]+", re.I)

_ROLE_WORD = re.compile(r"\b(assistant|associate|coordinator|specialist|manager|producer|intern|editor|writer|"
                        r"analyst|receptionist|director|designer|planner|stylist|agent|representative|lead|technician|tech|"
                        r"administrator|admin|bookkeeper|gardener|educator|officer|attendant|counselor|fellow|guard|"
                        r"usher|clerk|instructor|teacher|supervisor|aide|worker)\b", re.I)

_ROLE_PLURAL = re.compile(_ROLE_WORD.pattern[:-3] + r")s?\b", re.I)


# Section pages under /careers/ or /jobs/ that are never a posting.
_NOT_POSTING = re.compile(r"/(?:careers?|jobs?)/(?:benefits|internships?|students?|employers?|alumni[\w-]*|toolkit|search|join-(?:our-team|us|the-team)|students-and-graduates|externship-program|hiring-cycle|"
                          r"login|culture|our-[\w-]+|about[\w-]*|faqs?|events|teams?|locations?)/?$|"
                          # feeds, sign-out links, language copies and archive pages of the careers page itself
                          r"/jobs/all/|/jobs/(?:program|calendar)\.html$|/feed/?$|/wp-json/|/oembed|/sign-?(?:out|in|up)\b|/log-?(?:out|in)\b|/category/|"
                          r"/[a-z]{2}(?:-[a-z]{2})?/(?:careers?|jobs?)/?$", re.I)
_PAGE_TITLE = re.compile(r"^(?:current |open |all )?(?:jobs?|careers?|positions?|openings?|employment|opportunities|vacancies)"
                         r"(?: archives?| openings?| opportunities| listings?)?$", re.I)
_NO_OPENINGS = re.compile(r"\bno (?:current(?:ly)? |other )?(?:open|available|job|vacan|employment)\w*(?: job| career)?\s*"
                          r"(?:positions?|openings?|opportunit\w+|roles|vacancies|right now|at (?:this|the)|at)|"
                          r"job openings?\s+no items found|not (?:currently )?hiring|\bno jobs (?:are )?(?:currently )?(?:listed|posted|available)|"
                          r"\b(?:don['\u2019]t|do not) (?:currently )?have any (?:open|available|job)", re.I)
# Said by pages with nothing open, but also under a list of openings.
_CHECK_BACK = re.compile(r"\bcheck back\b.{0,20}\bfor (?:future|new) (?:job|opening|opportunit|position)", re.I)
# A posting published as a PDF: named for a role or as a job description.
_PDF_POSTING = re.compile(r"(?:^|[-_ ])(?:jd|job|position|hiring)(?:[-_ .]|$)|/jobs?/", re.I)
_PDF_OTHER = re.compile(r"application|benefit|policy|guide|handbook|form\b|notice|\bmap\b|report|adjunct|faculty", re.I)


def tidy_title(title: str) -> str:
    """The job's name without what the page wrapped round it."""
    t = re.sub(r"\s+", " ", title or "").strip()
    t = re.sub(r"^(?:we(?:['\u2019]re| are) hiring|now hiring|job opening|open position)\s*[:!\u2013-]\s*(?:an? )?", "", t, flags=re.I)
    m = re.match(r"apply (?:for|to be) (?:the |an? )?(.+?)(?: at .+)?!?$", t, re.I)
    if m and _ROLE_WORD.search(m.group(1)):
        t = m.group(1)
    t = re.sub(r"\s+(?:organi[sz]ation background|about the (?:role|position|job))$", "", t, flags=re.I)
    # "Youth Theater actively seeks a House Manager for" -> "House Manager"
    m = re.search(r"\b(?:seeks|is seeking|seeking)\s+(?:an?\s+|the\s+)?(?:(?:full|part)[- ]time\s+|experienced\s+)*"
                  r"((?:[A-Z][\w&/'.-]*\s+){0,5}[A-Z][\w'-]*)", t)
    if m and _ROLE_PLURAL.search(m.group(1)):
        t = m.group(1)
    # "The Acting Company | General Manager | External Posting": the part that names the role
    parts = [x.strip() for x in re.split(r"\s\|\s", t)]
    roles = [x for x in parts if _ROLE_PLURAL.search(x)]
    if len(parts) > 1 and len(roles) == 1:
        t = roles[0]
    t = re.sub(r"^(?:job|position) description\s*[:-]?\s+(?=\S)", "", t, flags=re.I)
    # The file's date left on the end: "Horticulture 09142026", "Manager 11 4 25".
    t = re.sub(r"[\s-]+(?:\d{6}|\d{8}|\d{1,2}[ .]\d{1,2}[ .](?:20)?\d\d)$", "", t)
    if t and t == t.lower():
        t = re.sub(r"\b(And|Of|The|For|To|In|At|A)\b", lambda m: m.group(1).lower() if m.start() else m.group(1), t.title())
    return t.strip()


def tidy_place(place: str) -> str:
    """"This is an on-site (890 & 280 Broadway, NYC) position." -> "890 & 280 Broadway, NYC"."""
    p = re.sub(r"\s+", " ", re.sub(r"</?[a-z]+\d?>", " ", place or "", flags=re.I)).strip(" .,-")
    if p == "New":                                # "New York" split across two lines
        return "New York, NY"
    if re.match(r"(?:this|the|our)\b", p, re.I):
        m = re.search(r"\(([^()]*\b(?:NYC|NY|New York|Manhattan|Brooklyn|Queens|Bronx|Staten Island)\b[^()]*)\)", p)
        if m:
            return m.group(1).strip()
    return p


def link_texts(page: str, base: str) -> dict[str, str]:
    """Address -> the words of its link."""
    out: dict[str, str] = {}
    for m in re.finditer(r"<a\b[^>]*?href=[\"']([^\"']+\.pdf[^\"']*)[\"'][^>]*>(.*?)</a>", page, re.S | re.I):
        words = re.sub(r"\s+", " ", html_to_text(m.group(2), limit=200)).strip()
        if words:
            out.setdefault(urljoin(base, m.group(1).replace("&amp;", "&")), words)
    return out


def pdf_posting(href: str, text: str = "") -> bool:
    path = unquote(urlparse(href).path)
    if not path.lower().endswith(".pdf"):
        return False
    name = path.rsplit("/", 1)[-1][:-4]
    words = re.sub(r"[-_]+", " ", name)
    # A file stored under a code ("be4a_9f03.pdf") is known only by its link's words.
    if text and len(text) < 90 and re.fullmatch(r"[0-9a-f ]{12,}", words) and not _PDF_OTHER.search(text):
        return bool(_ROLE_WORD.search(text))
    return not _PDF_OTHER.search(words) and bool(
        _ROLE_WORD.search(words) or _PDF_POSTING.search(name) or re.search(r"/jobs?/", path, re.I))


def pdf_detail(stub: dict, page: str) -> dict | None:
    """Title and text of a PDF posting; None when the PDF is not a job description."""
    page = page.replace("\ufb01", "fi").replace("\ufb02", "fl")       # ligatures: "Bene\ufb01ts"
    text = html_to_text(page, limit=12000)
    if not re.search(r"responsib|qualification|duties|requirements|\bis seeking\b", re.sub(r"\s+", " ", text), re.I):
        return None
    if run_ended(stub.get("url", ""), text):
        return None                         # "November 12-December 17", and that has passed
    lines = [html_to_text(x, limit=200).strip() for x in re.findall(r"<p>(.*?)</p>", page, re.S)][:40]
    rows = [x for x in text.split("\n") if x.strip()]
    if len(rows) > 60 and sum(len(x.split()) for x in rows) < 1.5 * len(rows):
        # One word per line: put the sentences back together, a line per bullet or heading.
        text = re.sub(r"\s*([\u25cf\u25cb\u2022])\s*", r"\n\1 ", re.sub(r"\s+", " ", text))
    title = ""
    for x in lines:
        m = re.search(r"(?:title|position posting|^position)\s*:\s*(\S.{3,89})$", x, re.I)
        if m:
            title = m.group(1).strip()
            break
    if not title:
        # Files that put every word on its own line: "Job / Title / Email / & / Design / Associate / Benefits".
        m = re.match(r"\W*(?:job |position )?(?:title|role):? (.{4,80}?) (?:Reports|Benefits|Schedule|Industry|Location|"
                     r"Salary|Type|Department|Team|Status|Supervisor|Position)\b", re.sub(r"\s+", " ", " ".join(lines)), re.I)
        if m:
            title = m.group(1).strip()
    if not title:
        # The heading: everything above the first "Label: value" line or sentence
        # (some files put every word of it on its own line).
        head: list[str] = []
        for x in lines[:12]:
            if ":" in x or len(x) > 80 or x.endswith("."):
                break
            head.append(x)
        title = re.sub(r"^(?:job description|position description)\s*[-–]?\s*", "", " ".join(head), flags=re.I).strip()
        if len(title) > 90:
            title = next((x for x in head if _ROLE_WORD.search(x)), "")
    if not title:
        name = unquote(urlparse(stub["url"]).path).rsplit("/", 1)[-1][:-4]
        title = re.sub(r"\s+", " ", re.sub(r"[-_]+|\bjd\b|\b20\d\d\b|\bhcm\b", " ", name, flags=re.I)).strip()
    if not title:
        return None
    m = re.search(r"\b((?:Staten Island|Brooklyn|Queens|Bronx|Manhattan|New York))\s*,\s*(?:NY|New York|N\.Y\.)", text)
    if not m:
        m = re.search(r"\bLocation:\s*([^\n]{4,60})", text)
        place = m.group(1).strip() if m else ""
        if "staten island" in text.lower():
            place = "Staten Island, NY"
    else:
        place = f"{m.group(1)}, NY"
    return {**stub, "title": tidy_title(title), "description": text, "needs_detail": False,
            "location": tidy_place(stub.get("location") or place)}


def fill_detail(stub: dict, f: Fetcher) -> dict | None:
    """Open a company-site posting and read what a board API would have given:
    title, location, text (and salary/dates where the page has JobPosting data)."""
    from .extract import job_posting_ld, parse_job_posting_ld
    r = f.get(stub["url"])
    if not r.ok:
        return None
    if urlparse(stub["url"]).path.lower().endswith(".pdf"):
        return pdf_detail(stub, r.text)
    ld = job_posting_ld(r.text)
    if ld:
        d = parse_job_posting_ld(ld)
        out = {**stub, **{k: v for k, v in d.items() if v}}
    else:
        text = html_to_text(r.text, limit=12000)
        # One page listing several jobs under these headings is not a posting:
        # its text would mix them (and their cities) into one.
        if len(re.findall(r"\b(?:Full|Part)[- ]Time (?:Positions|Openings|Opportunities)\b", text)) >= 2:
            return None
        heads = [html_to_text(h, limit=200).strip() for h in re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", r.text, re.I | re.S)]
        title = next((h for h in heads if _ROLE_WORD.search(h) and len(h) < 90), "")
        if not title:
            m = re.search(r"<title[^>]*>(.*?)</title>", r.text, re.I | re.S)
            title = re.split(r"\s[|\-–]\s", html_to_text(m.group(1), limit=200))[0].strip() if m else ""
        out = {**stub, "title": title, "description": text}
    out["needs_detail"] = False
    out["description"] = out.get("description") or html_to_text(r.text, limit=12000)
    text = out["description"]
    # A title without a role word ("Working with us") is the page, not the job:
    # look for the role named in the text ("...a full-time Casting & Media Assistant").
    # A page that says "<title> Job Details" has named its job, role word or not.
    if not _ROLE_WORD.search(out.get("title") or "") and not re.search(r"\S Job Details$", out.get("title") or ""):
        m = re.search(r"((?:[A-Z][\w+/.-]*[ \t]+(?:&[ \t]+)?){1,4}(?:Assistant|Associate|Coordinator|Specialist|Manager|"
                      r"Producer|Intern|Editor|Writer|Analyst|Receptionist|Designer|Planner|Stylist|Agent|Representative))\b", text)
        # On a careers page the role must come with its description: a menu item or a
        # staff member's title ("Library Assistant", "Executive Director") is no opening.
        if m and not (stub.get("is_careers_page") and not _SECTION_BODY.search(text[max(0, m.start() - 300): m.end() + 2500])):
            out["title"] = m.group(1).strip()
        elif stub.get("is_careers_page"):
            return None                     # "Careers", "Join the Team": the page itself, no opening on it
    # Location: an explicit "Location:" line, else a city-state at the end of the URL.
    if not out.get("location"):
        m = re.search(r"\bLocation\s*:\s*([^|\n$]{2,60}?)(?:\s{2,}|\||\$|\n|$)", text)
        if m:
            out["location"] = m.group(1).strip(" ,.-")
        else:
            m = re.search(r"-([A-Z][a-z]+(?:-[A-Z][a-z]+)*)-([A-Z]{2})/?$", out["url"])
            if m:
                out["location"] = f"{m.group(1).replace('-', ' ')}, {m.group(2)}"
            elif re.search(r"-Remote(?:-|/|$)", out["url"]):
                out["location"] = "Remote"
    out["title"] = re.sub(r"\s+Job Details$", "", re.sub(r"\s+", " ", out.get("title") or "").strip())
    # "Production Coordinator at ALICE + OLIVIA": drop the employer suffix.
    m = re.search(r"\s+at\s+(.{2,60})$", out["title"])
    if m and _norm(m.group(1)) and _norm(m.group(1)) == _norm(out.get("company") or ""):
        out["title"] = out["title"][:m.start()].strip()
    # Still no location: the first "City, ST" or "City, United States" in the
    # page header ("Production Coordinator New York , United States").
    if not out.get("location"):
        m = re.search(r"\b((?:[A-Z][a-z]+ ){0,2}[A-Z][a-z]+)\s*,\s*(United States|USA|[A-Z]{2})\b", text[:4000])
        if m:
            out["location"] = f"{m.group(1)}, {m.group(2)}"
    out["title"] = tidy_title(out["title"])
    out["location"] = tidy_place(out.get("location") or "")
    if _PAGE_TITLE.match(out["title"]):
        return None                         # "Jobs Archives": a list, not a job
    return out if out["title"] else None


# Roles named in a heading of a page that lists its openings one under another.
_ROLE_HEADING = re.compile(_ROLE_WORD.pattern[:-3] + r"|ushers?|reporter|attendant|clerk|technician|administrator|officer|"
                           r"registrar|preparator|curator|archivist|educator|teacher|instructor|assistants|associates|"
                           r"counselor|librarian|nurse|psychologist|custodian|host|cashier|monitor|proctor|accountant|"
                           r"organizer|liaison|dean|paralegal|attorney|fellow)\b", re.I)
_SECTION_BODY = re.compile(r"responsibilit|qualification|duties|requirements|compensation|salary|ideal candidate|to apply", re.I)
_ASSET = re.compile(r"\.(?:css|js|png|jpe?g|svg|gif|webp|ico|woff2?)$|/wp-content/(?:plugins|themes)/|\{\{|%7B%7B", re.I)


def page_sections(page: str, url: str) -> list[dict]:
    """The openings written out on the careers page itself, one per heading.

    Each becomes its own posting at <page>#<title>, with only its own text, so
    several jobs on one page are neither merged nor reduced to the first."""
    body = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", " ", page, flags=re.S | re.I)
    labelled, heads = [], []
    for m in re.finditer(r"<(h[1-6]|summary|strong|b)\b[^>]*>(.*?)</\1>", body, re.S | re.I):
        tag, text = m.group(1).lower(), re.sub(r"\s+", " ", html_to_text(m.group(2), limit=200)).strip(" :")
        lab = re.match(r"(?:job |position )?title:\s*(.{4,90})$", text, re.I)
        if lab:
            labelled.append((m.start(), m.end(), 1, lab.group(1).strip()))
        elif tag not in ("strong", "b"):
            heads.append((m.start(), m.end(), 0 if tag == "summary" else int(tag[1]), text))
    marks = labelled or heads
    out, seen = [], set()
    for i, (_, end, level, title) in enumerate(marks):
        if not (4 < len(title) < 90 and _ROLE_HEADING.search(title)) or re.search(r"[?!]|\binternships?\b.*:", title, re.I):
            continue
        # Up to the next heading of the same rank or higher; a job's own
        # sub-headings ("Qualifications") are lower and stay inside it.
        stop = next((b for b, _, lv, _ in marks[i + 1:] if (lv <= level if level else lv == 0)), len(body))
        if not level:
            stop = min(stop, next((b for b, _, lv, _ in marks[i + 1:] if 0 < lv <= 2), len(body)))
        text = html_to_text(body[end:stop], limit=12000).strip()
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        if slug in seen:
            continue
        stub = {"title": tidy_title(title.title() if title.isupper() else title), "location": "", "ats_provider": "company_site"}
        if len(text) >= 300 and _SECTION_BODY.search(text):
            m = re.search(r"\bLocation\s*:\s*([^|\n$]{2,60})", text)
            link = f"{url.split('#')[0]}#{slug}"
            out.append({**stub, "url": link, "application_url": link, "description": f"{title}\n{text}",
                        "location": tidy_place(m.group(1)) if m else "", "needs_detail": False})
            seen.add(slug)
        else:
            pdf = next((h for h in links(body[end:stop], url) if urlparse(h).path.lower().endswith(".pdf")), "")
            if pdf:
                out.append({**stub, "url": pdf, "application_url": pdf, "needs_detail": True})
                seen.add(slug)
    return out


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def sitemap_job_urls(website: str, f: Fetcher, limit: int = 400) -> list[str]:
    base = normalise_site(website)
    if not base:
        return []
    found: list[str] = []
    queue = [urljoin(base, "/sitemap.xml"), urljoin(base, "/sitemap_index.xml")]
    seen = set()
    while queue and len(found) < limit:
        sm = queue.pop(0)
        if sm in seen:
            continue
        seen.add(sm)
        r = f.get(sm)
        if not r.ok:
            continue
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", r.text)
        for loc in locs:
            if loc.endswith(".xml") and len(seen) < 12:
                queue.append(loc)
            elif JOB_URL_RE.search(urlparse(loc).path):
                found.append(loc)
    return found[:limit]


def scrape_careers_page(careers_url: str, f: Fetcher) -> list[dict]:
    """Last-resort extraction of job links from a company-hosted careers page."""
    r = f.get(careers_url)
    if not r.ok:
        return []
    out, seen = [], set()
    # An employer's page on an industry job board (EntertainmentCareers.net
    # "c-<company>-jobs"): only that company's postings count, never the
    # board's featured jobs from other companies shown beside them.
    own = re.search(r"entertainmentcareers\.net/c-([^/?#]+?)-jobs", r.url, re.I)
    own_key = re.sub(r"[^a-z0-9]", "", own.group(1).lower()) if own else ""
    if own and re.search(r"Showing 0\S*0 of 0", r.text):
        return []
    words = link_texts(r.text, r.url)
    for href in links(r.text, r.url):
        p = urlparse(href)
        if p.scheme not in ("http", "https") or re.search(r"\bformat=(?:rss|ical|json)\b|\bfeed=|\bloc(?:ale)?=(?!en)", p.query, re.I):
            continue
        if p.scheme == "http" and r.url.startswith("https://") and p.netloc == urlparse(r.url).netloc:
            href = "https" + href[4:]               # an old plain link on a secure site
        if _ASSET.search(p.path):
            continue
        if not (JOB_URL_RE.search(p.path) or (not own and pdf_posting(href, words.get(href, "")))) or _NOT_POSTING.search(p.path):
            continue
        if p.path.lower().endswith(".pdf") and not pdf_posting(href, words.get(href, "")):
            continue
        seg = re.sub(r"[^a-z0-9]", "", p.path.lstrip("/").split("/")[0].lower())
        # "goldcrest-post" postings on the "goldcrest-post-productions-ltd" page: either may be the longer name.
        if own and not (seg.startswith(own_key) or own_key.startswith(seg)) or (own and len(seg) < 4):
            continue
        if href in seen or p.path.rstrip("/") in {"/jobs", "/careers"}:
            continue
        seen.add(href)
        out.append({"url": href, "application_url": href, "title": "",
                    "location": "", "ats_provider": "company_site", "needs_detail": True})
    if not out and _NO_OPENINGS.search(html_to_text(r.text, limit=20000)):
        return []
    if not out:
        out = page_sections(r.text, r.url)
    if not out and _CHECK_BACK.search(html_to_text(r.text, limit=20000)):
        return []
    if not out:
        # A careers page with no posting links may be the posting itself.
        out.append({"url": r.url, "application_url": r.url, "title": "", "location": "",
                    "ats_provider": "company_site", "needs_detail": True, "is_careers_page": True})
    return out[:200]
