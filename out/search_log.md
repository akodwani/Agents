# Search log

Generated 2026-12-23T16:07:53Z.

## Run conditions — read this first

**Runs of 2026-12-11, 2026-12-16, 2026-12-17, 2026-12-22 and 2026-12-23** (iterations 6–82); retuned to the candidate's two-track brief on 2026-12-17. This run had direct access to the public ATS job-board
APIs (Greenhouse, Lever, Ashby, Workable, Recruitee, Jobvite, iCIMS) plus eight Workday tenants and
Paylocity, after the network allowlist was extended for this purpose. Employer homepages and
careers sites on their own domains are reachable only once the candidate has approved them (see the
"Company careers websites" table); everywhere else:

- Boards were found by probing the ATS APIs directly with slugs of each employer's full name
  (accepted only on a company-name match), plus 16 web searches restricted to ATS hosts.
- **Workday** tenants answered with HTTP 429 (bot protection) for most requests from this machine;
  those were recorded as blocked and not retried. Postings there are mostly `UNCERTAIN`.
- **SmartRecruiters**' API disallows crawlers in robots.txt (all but LinkedIn's), so it was not
  used; SmartRecruiters postings were verified from their public pages only.

**The September run (iterations 1–5)** had no direct web access at all; its 90 postings were found
through search only. Re-verified on 2026-12-11, three months on: 71 were closed (HTTP 404, the ATS
API no longer listing them, or explicit "this job has expired" text), 3 were still open.

Verification is authoritative where the ATS exposes the posting: a job counts as open only if the
employer's own board API still lists it *and* its page loads without closure language.

**Backstage and Mandy (checked 2026-12-21):** both sites answer every automated request, even for robots.txt, with a Cloudflare CAPTCHA page. They are recorded as inaccessible to the crawler, which never requests them. Their postings come in only through search-engine results (`search_plan.py --boards`) as leads held at Research only, with title and any pay or place taken from the search result, marked unchecked.

**PDF postings (from 2026-12-23):** jobs published only as PDF files on an employer's careers page are read too. They are held at "likely live" at most, because the file can stay online after the job is filled.

**Duplicate check fixed (2026-12-23):** different jobs at one employer had been merged when they shared the same company text. Boards with more than one posting were re-read the same day, which recovered 641 jobs (all tiers).



## Company careers websites

Found by searching for each new employer's careers page (`tools/career_sites.py`). A site is read only after access is approved and only where robots.txt allows it.

| Site | Employer(s) | Status | Note |
|---|---|---|---|
| ats.rippling.com | ITV America | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| careers.ralphlauren.com | Ralph Lauren | Blocks automated readers (not retried) | answers with a holding page (HTTP 202), likely a bot check; not retried |
| jobs.rand.org | RAND Corporation | Blocks automated readers (not retried) | blocked with HTTP 429; not retried |
| signaturetheatre.org | Signature Theatre Company | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| www.jcrew.com | J.Crew, Madewell | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| www.magendavidyeshivah.org | Mdyhs | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| www.michaelkors.com | Michael Kors | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| www.moma.org | Museum of Modern Art | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| www.theory.com | Theory | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| www.warbyparker.com | Warby Parker | Blocks automated readers (not retried) | blocked with HTTP 403; not retried |
| apple.com | Apple TV+ | Waiting for access approval | redirects to apple.com; not requested (job list is built in the browser) |
| careers-audacy.icims.com | Audacy | Waiting for access approval | this environment does not allow the site yet |
| jobs.apple.com | Apple TV+ | Waiting for access approval | redirects to apple.com, which needs access |
| jobs.jobvite.com | WNYC / New York Public Radio | Waiting for access approval | job board linked from the employer's careers page |
| www.seedcommons.org | Seed Commons | Waiting for access approval | page says no open positions; access not requested |
| allstars.org | All Stars Project | Readable (crawled) | robots.txt allows it and the page loads |
| anthologyfilmarchives.org | Anthology Film Archives | Readable (crawled) | robots.txt allows it and the page loads |
| aperture.org | Aperture Foundation | Readable (crawled) | robots.txt allows it and the page loads |
| app.trinethire.com | Learning Through an Expanded Arts Program, Mccarton Foundation for Developmental Disabilities | Readable (crawled) | robots.txt allows it and the page loads |
| bricartsmedia.bamboohr.com | BRIC | Readable (crawled) | approved 2026-12-23; board read |
| bricartsmedia.org | BRIC | Readable (crawled) | robots.txt allows it and the page loads |
| buck.co | Buck | Readable (crawled) | robots.txt allows it and the page loads |
| canvas.krea.ai | Krea AI | Readable (crawled) | robots.txt allows it and the page loads |
| careers.adobe.com | Frame.io | Readable (crawled) | robots.txt allows it and the page loads |
| careers.paramount.com | Paramount | Readable (crawled) | robots.txt allows it and the page loads |
| careers.pvh.com | Calvin Klein, PVH | Readable (crawled) | careers site is built in JavaScript (Phenom); the crawler cannot list its jobs from the page yet |
| careers.tapestry.com | Coach, Kate Spade, Tapestry | Readable (crawled) | readable, but the job list is built in JavaScript (SuccessFactors); the crawler cannot list jobs from the page yet |
| centaur.ai | Centaur Labs | Readable (crawled) | robots.txt allows it and the page loads |
| centaurlabs.com | Centaur Labs | Readable (crawled) | robots.txt allows it and the page loads |
| communityroots.org | Community Roots Charter School | Readable (crawled) | robots.txt allows it and the page loads |
| dancetheatreofharlem.org | Dance Theatre of Harlem | Readable (crawled) | robots.txt allows it and the page loads |
| deepdub.ai | Deepdub | Readable (crawled) | robots.txt allows it and the page loads |
| e4e.org | Educators for Excellence | Readable (crawled) | robots.txt allows it and the page loads |
| entertainmentcareers.net | Buchwald, Jim Carnahan Casting | Readable (crawled) | robots.txt allows it and the page loads |
| fieldofvision.org | Field of Vision | Readable (crawled) | robots.txt allows it and the page loads |
| filmforum.org | Film Forum | Readable (crawled) | robots.txt allows it and the page loads |
| firelightmedia.tv | Firelight Media | Readable (crawled) | robots.txt allows it and the page loads |
| flawlessai.com | Flawless AI | Readable (crawled) | robots.txt allows it and the page loads |
| forrester.com | Forrester | Readable (crawled) | robots.txt allows it and the page loads |
| fpatheatre.com | Fellowship for the Performing Arts | Readable (crawled) | robots.txt allows it and the page loads |
| frame.io | Frame.io | Readable (crawled) | robots.txt allows it and the page loads |
| globalkids.org | Global Kids | Readable (crawled) | robots.txt allows it and the page loads |
| harborpicturecompany.com | Harbor Picture Company | Readable (crawled) | robots.txt allows it and the page loads |
| irishartscenter.applytojob.com | An Claidheamh Soluis | Readable (crawled) | robots.txt allows it and the page loads |
| marcjacobs.applytojob.com | Marc Jacobs | Readable (crawled) | robots.txt allows it and the page loads |
| movingimage.org | Museum of the Moving Image | Readable (crawled) | robots.txt allows it and the page loads |
| movingimage.us | Museum of the Moving Image | Readable (crawled) | robots.txt allows it and the page loads |
| nepgroup.com | NEP Virtual Studios | Readable (crawled) | robots.txt allows it and the page loads |
| nutopia.com | Nutopia | Readable (crawled) | robots.txt allows it and the page loads |
| nypl.pinpointhq.com | New York Public Library | Readable (crawled) | robots.txt allows it and the page loads |
| nypublicradio.org | WNYC / New York Public Radio | Readable (crawled) | robots.txt allows it and the page loads |
| opportunitynetwork.org | New York Opportunity Network | Readable (crawled) | robots.txt allows it and the page loads |
| oslmusic.org | St Lukes Chamber Ensemble | Readable (crawled) | robots.txt allows it and the page loads |
| papercup.com | Papercup | Readable (crawled) | robots.txt allows it and the page loads |
| pucknews.applytojob.com | Puck | Readable (crawled) | robots.txt allows it and the page loads |
| ragbone.applytojob.com | Rag & Bone | Readable (crawled) | robots.txt allows it and the page loads |
| rand.wd5.myworkdayjobs.com | RAND Corporation | Readable (crawled) | robots.txt allows it and the page loads |
| reacschool.schoolinsites.com | Rochdale Early Advantage Charter School | Readable (crawled) | robots.txt allows it and the page loads |
| rooftopfilms.com | Rooftop Films | Readable (crawled) | robots.txt allows it and the page loads |
| rosalyn-yalow-charter-school.breezy.hr | Rosalyn Yalow Charter School | Readable (crawled) | robots.txt allows it and the page loads |
| sundance.org | Sundance Institute | Readable (crawled) | robots.txt allows it and the page loads |
| thegotham.org | The Gotham Film & Media Institute | Readable (crawled) | robots.txt allows it and the page loads |
| tribecafilm.applytojob.com | Tribeca Enterprises | Readable (crawled) | robots.txt allows it and the page loads |
| tribecafilm.com | Tribeca Enterprises | Readable (crawled) | robots.txt allows it and the page loads |
| wonderdynamics.applytojob.com | Wonder Dynamics | Readable (crawled) | robots.txt allows it and the page loads |
| www.aegm.com | A+E Global Media | Readable (crawled) | robots.txt allows it and the page loads |
| www.aimeleondore.com | Aime Leon Dore | Readable (crawled) | robots.txt allows it and the page loads |
| www.anthologyfilmarchives.org | Anthology Film Archives | Readable (crawled) | robots.txt allows it and the page loads |
| www.bam.org | Brooklyn Academy of Music | Readable (crawled) | robots.txt allows it and the page loads |
| www.brooklynkids.org | Brooklyn Childrens Museum Corp | Readable (crawled) | robots.txt allows it and the page loads |
| www.capriholdings.com | Michael Kors | Readable (crawled) | links on to Michael Kors and Jimmy Choo careers pages |
| www.communityroots.org | Community Roots Charter School | Readable (crawled) | robots.txt allows it and the page loads |
| www.csi.cuny.edu | College of Staten Island Auxiliary Services Corp | Readable (crawled) | robots.txt allows it and the page loads |
| www.disneycareers.com | The Walt Disney Company | Readable (crawled) | robots.txt allows it and the page loads |
| www.entertainmentcareers.net | 3 Arts Entertainment, A3 Artists Agency, All3Media America, Amazon MGM Studios, Anonymous Content, ArtClass, Banijay Americas, Biscuit Filmworks, Bleecker Street, Bungalow Media + Entertainment, Chelsea Pictures, Cinetic Media, Company 3, Concordia Studio, Creative Artists Agency, Eyeline Studios, Fremantle, Goldcrest Post, Grandview, Grant Wilfley Casting, IMG Models, Imagine Entertainment, Innovative Artists, Killer Films, Kino Lorber, Lionsgate, Magnolia Pictures, Milk Studios, PRETTYBIRD, Psyop, RadicalMedia, Range Media Partners, SMUGGLER, Story Syndicate, Truly Original, Union Editorial, Untitled Entertainment, WME, Warner Bros. Discovery | Readable (crawled) | robots.txt allows it and the page loads |
| www.filmlinc.org | Film at Lincoln Center | Readable (crawled) | robots.txt allows it and the page loads |
| www.firelightmedia.tv | Firelight Media | Readable (crawled) | robots.txt allows it and the page loads |
| www.forrester.com | Forrester | Readable (crawled) | robots.txt allows it and the page loads |
| www.globalkids.org | Global Kids | Readable (crawled) | robots.txt allows it and the page loads |
| www.iheartmedia.com | iHeartMedia | Readable (crawled) | robots.txt allows it and the page loads |
| www.iheartmediacareers.com | iHeartMedia | Readable (crawled) | robots.txt allows it and the page loads |
| www.ipsos.com | Ipsos | Readable (crawled) | robots.txt allows it and the page loads |
| www.law.cuny.edu | City University of New York School of Law Foundation | Readable (crawled) | robots.txt allows it and the page loads |
| www.mnn.org | Manhattan Community Access Corporation | Readable (crawled) | robots.txt allows it and the page loads |
| www.monks.com | Media.Monks | Readable (crawled) | robots.txt allows it and the page loads |
| www.nepgroup.com | NEP Virtual Studios | Readable (crawled) | robots.txt allows it and the page loads |
| www.nyc.gov | Mayors Fund to Advance New York City, NYC Mayor's Office of Media and Entertainment, Workforce Development Corp | Readable (crawled) | robots.txt allows it and the page loads |
| www.papercup.com | Papercup | Readable (crawled) | robots.txt allows it and the page loads |
| www.pewresearch.org | Pew Research Center | Readable (crawled) | robots.txt allows it and the page loads |
| www.respeecher.com | Respeecher | Readable (crawled) | robots.txt allows it and the page loads |
| www.rws.com | Papercup | Readable (crawled) | robots.txt allows it and the page loads |
| www.sundance.org | Sundance Institute | Readable (crawled) | robots.txt allows it and the page loads |
| www.tapestry.com | Coach, Kate Spade, Tapestry | Readable (crawled) | robots.txt allows it and the page loads |
| www.theparisreview.org | Paris Review Foundation | Readable (crawled) | robots.txt allows it and the page loads |
| www.weareroku.com | Roku Media | Readable (crawled) | robots.txt allows it and the page loads |
| www.wnet.org | WNET / The WNET Group | Readable (crawled) | robots.txt allows it and the page loads |
| www.work.co | Work & Co | Readable (crawled) | robots.txt allows it and the page loads |
| careers.siriusxm.com | SiriusXM | Unreachable | network: ConnectionError: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer')) |
| ghettofilm.org | Ghetto Film School | Unreachable | HTTP 404 |
| numismatics.org | American Numismatic Society | Unreachable | network: ConnectionError: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer')) |
| www.ghettofilm.org | Ghetto Film School | Unreachable | HTTP 404 |
| www.hannahsenesh.org | Hannah Senesh Community Day School | Unreachable | HTTP 404 |

Employers looked up so far: **305**; still to look up: **653**.

## Iterations

### Iteration 1 (2026-09-06T16:47:37Z → 2026-09-06T16:47:37Z)

- candidates seen: 80
- verified: 0
- admitted: 18
- rejected: 0
- why this iteration expanded: seed sweep: Tier A titles (development, physical production, AI creative) against public ATS boards

### Iteration 2 (2026-09-06T16:47:37Z → 2026-09-06T16:47:37Z)

- candidates seen: 80
- verified: 0
- admitted: 18
- rejected: 0
- why this iteration expanded: expansion: major NYC employers surfaced via SmartRecruiters/Workday; added lifestyle-first query axis (35-hour weeks)

### Iteration 3 (2026-09-06T16:47:37Z → 2026-09-06T16:47:37Z)

- candidates seen: 80
- verified: 0
- admitted: 18
- rejected: 0
- why this iteration expanded: expansion: Tier B research/editorial and film-nonprofit employers; targeted A24 board after A24 appeared with no direct link

### Iteration 4 (2026-09-06T16:47:37Z → 2026-09-06T16:47:37Z)

- candidates seen: 60
- verified: 0
- admitted: 18
- rejected: 0
- why this iteration expanded: expansion: production finance (matches candidate's finance background), trend research, casting-adjacent and creative-technology titles

### Iteration 5 (2026-09-06T16:47:37Z → 2026-09-06T16:47:37Z)

- candidates seen: 80
- verified: 90
- admitted: 18
- rejected: 0
- why this iteration expanded: expansion: content operations, policy/institutional research, generative-video studios, remote writing; employer universe mined from admitted postings

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 0 of 89 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.9 vs freedom-professional 66.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 26 admitted.
9. Links failing verification: 0 DEAD, 86 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: boards-api.greenhouse.io, api.lever.co, api.ashbyhq.com, apply.workable.com, api.smartrecruiters.com, job-boards.greenhouse.io, jobs.lever.co, jobs.ashbyhq.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com.


### Iteration 6 (2026-12-11T03:39:19Z → 2026-12-11T03:48:46Z)

- candidates seen: 1211
- verified: 60
- admitted: 131
- rejected: 74
- new titles discovered: administrative analyst, administrative assistant, administrative program assistant, advisement career specialist, assistant controller, assistant video editor, associate counsel, associate editor, associate photo editor, business development representative emea, campus benefits coordinator, career connections coordinator, communications and media relations coordinator, coordinator integrated marketing, coordinator of administrative services, coordinator of data and evaluation, copywriter, creator success specialist, cuny edge program support coordinator, editorial producer big money in the morning, education specialist, education specialist younger youth, employment specialist, esol coordinator, executive assistant, executive assistant creator ops red seat ventures, executive assistant nyt wirecutter, executive assistant to the president, executive producer america actually, finance associate, freelance video scriptwriter tech founders, fullstack web development peer tutor, grants associate, hr and grants administration assistant, hra domestic violence services dvs coordinated entry coordinator, human resources associate, industry specialist, instructional designer learning and development project management office, legal department assistant, licensing coordinator licensing partnerships
- new employers discovered: AI Social Media, Social Media, Scorpion Studios, United States. Post, Television Post, Rich Media, Marketing Post, Fox News Media
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 6 boards found among 40 employers without one

**Self-critique:**

1. Underrepresented families: ai_creative_production.
2. Source types not yet exhausted: 28 employers in the database have never been crawled.
3. Companies not yet crawled: 28 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: administrative analyst, administrative assistant, administrative program assistant, advisement career specialist, assistant controller, assistant video editor, associate counsel, associate editor, associate photo editor, business development representative emea, campus benefits coordinator, career connections coordinator, communications and media relations coordinator, coordinator integrated marketing, coordinator of administrative services, coordinator of data and evaluation, copywriter, creator success specialist, cuny edge program support coordinator, editorial producer big money in the morning, education specialist, education specialist younger youth, employment specialist, esol coordinator, executive assistant, executive assistant creator ops red seat ventures, executive assistant nyt wirecutter, executive assistant to the president, executive producer america actually, finance associate, freelance video scriptwriter tech founders, fullstack web development peer tutor, grants associate, hr and grants administration assistant, hra domestic violence services dvs coordinated entry coordinator, human resources associate, industry specialist, instructional designer learning and development project management office, legal department assistant, licensing coordinator licensing partnerships, math school support specialist, office assistant, payroll administrative services coordinator, personnel coordinator temporary, post production delivery executive tv, postdoc researcher, postdoctoral research fellow, producer create or destroy, professional development quality assurance associate, program assistant, program assistant recruitment enrollment, program operations assistant, program operations specialist, quality improvement specialist city bilingual pdi, quality improvement specialist mid hudson, recruitment specialist, research administrator, research engineer, research engineer software engineer cybersecurity benchmarks, research interviewer, research scientist engineer reinforcement learning infrastructure, research scientist engineer training infrastructure, school arrival dismissal support specialist, seasonal customer care associate multiple shifts available, security platform and vulnerability management specialist, social media content creator, strategic project specialist, tax resolution assistant united states or u s territories, technical customer support specialist, telephone research interviewer, workforce specialist financial aid liaison.
5. Analytics/corporate over-production check: 8 of 144 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.4 vs freedom-professional 65.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 98 admitted.
9. Links failing verification: 71 DEAD, 70 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com.


### Iteration 7 (2026-12-11T03:48:46Z → 2026-12-11T03:56:14Z)

- candidates seen: 4839
- verified: 60
- admitted: 16
- rejected: 21
- new titles discovered: admin coordinator, ai text validation specialist czech language, associate, associate creative strategist, audio content recorder english language australian regional variant, audio quality control specialist, audio recording specialist with english singapore regional variant, audio transcription specialist arabic language, content creator
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 6 boards found among 40 employers without one

**Self-critique:**

1. Underrepresented families: ai_creative_production.
2. Source types not yet exhausted: 28 employers in the database have never been crawled.
3. Companies not yet crawled: 28 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: admin coordinator, ai text validation specialist czech language, associate, associate creative strategist, audio content recorder english language australian regional variant, audio quality control specialist, audio recording specialist with english singapore regional variant, audio transcription specialist arabic language, content creator.
5. Analytics/corporate over-production check: 8 of 159 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.4 vs freedom-professional 65.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 108 admitted.
9. Links failing verification: 72 DEAD, 47 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 8 (2026-12-11T03:56:14Z → 2026-12-11T04:01:59Z)

- candidates seen: 0
- verified: 47
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 7 boards found among 40 employers without one

**Self-critique:**

1. Underrepresented families: ai_creative_production.
2. Source types not yet exhausted: 28 employers in the database have never been crawled.
3. Companies not yet crawled: 28 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 8 of 159 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.4 vs freedom-professional 65.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 108 admitted.
9. Links failing verification: 72 DEAD, 35 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 9 (2026-12-11T04:01:59Z → 2026-12-11T04:07:59Z)

- candidates seen: 0
- verified: 35
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 8 boards found among 40 employers without one

**Self-critique:**

1. Underrepresented families: ai_creative_production.
2. Source types not yet exhausted: 14 employers in the database have never been crawled.
3. Companies not yet crawled: 14 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 8 of 159 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.4 vs freedom-professional 65.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 108 admitted.
9. Links failing verification: 72 DEAD, 30 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 10 (2026-12-11T04:07:59Z → 2026-12-11T04:12:53Z)

- candidates seen: 0
- verified: 30
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 6 boards found among 40 employers without one

**Self-critique:**

1. Underrepresented families: ai_creative_production.
2. Source types not yet exhausted: 14 employers in the database have never been crawled.
3. Companies not yet crawled: 14 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 8 of 159 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.4 vs freedom-professional 65.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 108 admitted.
9. Links failing verification: 72 DEAD, 23 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 11 (2026-12-11T04:13:02Z → 2026-12-11T04:23:27Z)

- candidates seen: 634
- verified: 44
- admitted: 32
- rejected: 54
- new titles discovered: analyst marketing financial planning, forward deployed creative, influencer marketing coordinator, morning brew daily producer, performance creative strategist paid ads, program delivery coordinator, wikimania scholarships and event coordinator
- new employers discovered: Retail Media, About Sony Music Entertainment, At Sony Music Entertainment, Provident Entertainment
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 10 boards found among 58 employers without one

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 18 employers in the database have never been crawled.
3. Companies not yet crawled: 18 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: analyst marketing financial planning, forward deployed creative, influencer marketing coordinator, morning brew daily producer, performance creative strategist paid ads, program delivery coordinator, wikimania scholarships and event coordinator.
5. Analytics/corporate over-production check: 8 of 186 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.2 vs freedom-professional 65.4; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 120 admitted.
9. Links failing verification: 72 DEAD, 19 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 12 (2026-12-11T04:23:27Z → 2026-12-11T04:25:05Z)

- candidates seen: 0
- verified: 19
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 4 employers without one

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 8 of 186 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.2 vs freedom-professional 65.4; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 120 admitted.
9. Links failing verification: 72 DEAD, 19 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 13 (2026-12-11T04:25:05Z → 2026-12-11T04:26:19Z)

- candidates seen: 0
- verified: 19
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 8 of 186 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.2 vs freedom-professional 65.4; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 120 admitted.
9. Links failing verification: 72 DEAD, 15 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 14 (2026-12-11T04:26:19Z → 2026-12-11T04:27:10Z)

- candidates seen: 0
- verified: 15
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 8 of 186 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 61.2 vs freedom-professional 65.4; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 120 admitted.
9. Links failing verification: 72 DEAD, 15 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 15 (2026-12-11T04:36:42Z → 2026-12-11T04:40:22Z)

- candidates seen: 7572
- verified: 60
- admitted: 206
- rejected: 233
- new titles discovered: adobe multi solution architect content supply chain us, ai development editor, analyst partner ops, analyst spec adherence, assistant, billing specialist, booking producer semafor video, broadcast operations technician, c c internship coordinator, client coordinator, coordinator people data operations workday, creative advisor human frontier collective, digital content editor, event coordinator, executive producer, forward deployed researcher, global benefits specialist, local news producer, market development representative east, multiplatform morning executive producer, national digital news curator, ogilvy creative summer internship, online news producer, operations technician, packaging assistant nights, producer the guy benson show, recruiting coordinator, research advisor human frontier collective, updates writer commerce, video producer fellowship
- new employers discovered: TV News-Creative Services Productions, ASSIST.
 Post, Job Description 
 AMC Global Media, RLJE Films, AMC Global Media, Hearst Midwest Media
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 80 of 89 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 278 employers in the database have never been crawled.
3. Companies not yet crawled: 278 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: adobe multi solution architect content supply chain us, ai development editor, analyst partner ops, analyst spec adherence, assistant, billing specialist, booking producer semafor video, broadcast operations technician, c c internship coordinator, client coordinator, coordinator people data operations workday, creative advisor human frontier collective, digital content editor, event coordinator, executive producer, forward deployed researcher, global benefits specialist, local news producer, market development representative east, multiplatform morning executive producer, national digital news curator, ogilvy creative summer internship, online news producer, operations technician, packaging assistant nights, producer the guy benson show, recruiting coordinator, research advisor human frontier collective, updates writer commerce, video producer fellowship.
5. Analytics/corporate over-production check: 7 of 174 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 85 admitted.
9. Links failing verification: 73 DEAD, 113 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 16 (2026-12-11T04:40:22Z → 2026-12-11T04:43:34Z)

- candidates seen: 603
- verified: 60
- admitted: 14
- rejected: 41
- new titles discovered: analyst theatrical
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 6 employers without one; posting text fetched for 2 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 198 employers in the database have never been crawled.
3. Companies not yet crawled: 198 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: analyst theatrical.
5. Analytics/corporate over-production check: 7 of 175 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 85 admitted.
9. Links failing verification: 73 DEAD, 75 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 17 (2026-12-11T04:43:34Z → 2026-12-11T04:46:03Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 7 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 118 employers in the database have never been crawled.
3. Companies not yet crawled: 118 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 7 of 175 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 85 admitted.
9. Links failing verification: 73 DEAD, 32 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 18 (2026-12-11T04:46:03Z → 2026-12-11T04:47:58Z)

- candidates seen: 0
- verified: 32
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 7 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 38 employers in the database have never been crawled.
3. Companies not yet crawled: 38 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 7 of 175 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 85 admitted.
9. Links failing verification: 73 DEAD, 19 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 19 (2026-12-11T04:47:58Z → 2026-12-11T04:48:55Z)

- candidates seen: 0
- verified: 19
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 7 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 7 of 175 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 85 admitted.
9. Links failing verification: 73 DEAD, 19 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, vhr-pbs.wd115.myworkdayjobs.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com.


### Iteration 20 (2026-12-16T16:53:19Z → 2026-12-16T16:59:39Z)

- candidates seen: 7579
- verified: 60
- admitted: 183
- rejected: 210
- new titles discovered: automotive market valuation specialist, hris analyst, payroll analyst
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 58 of 66 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 278 employers in the database have never been crawled.
3. Companies not yet crawled: 278 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: automotive market valuation specialist, hris analyst, payroll analyst.
5. Analytics/corporate over-production check: 7 of 182 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.5; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 89 admitted.
9. Links failing verification: 74 DEAD, 106 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 21 (2026-12-16T16:59:39Z → 2026-12-16T17:03:23Z)

- candidates seen: 1795
- verified: 60
- admitted: 25
- rejected: 52
- new titles discovered: audio description script writer hindi, english web novel editorial specialist romance fantasy fully, freelance sign language talents for tv film production descriptive video work, market activation event outreach coordinator, performance promotion specialist
- new employers discovered: DATA PROTECTION POLICY Keywords Studios, Digital Media, Creative Media, Benefits Keywords Studios
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 202 employers in the database have never been crawled.
3. Companies not yet crawled: 202 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: audio description script writer hindi, english web novel editorial specialist romance fantasy fully, freelance sign language talents for tv film production descriptive video work, market activation event outreach coordinator, performance promotion specialist.
5. Analytics/corporate over-production check: 7 of 185 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.5; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 91 admitted.
9. Links failing verification: 75 DEAD, 90 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 22 (2026-12-16T17:03:23Z → 2026-12-16T17:06:21Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 3
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 4 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 122 employers in the database have never been crawled.
3. Companies not yet crawled: 122 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 7 of 183 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.5; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 89 admitted.
9. Links failing verification: 78 DEAD, 56 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 23 (2026-12-16T17:06:21Z → 2026-12-16T17:09:34Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 42 employers in the database have never been crawled.
3. Companies not yet crawled: 42 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 7 of 183 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.5; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 89 admitted.
9. Links failing verification: 78 DEAD, 36 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, vhr-pbs.wd115.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 24 (2026-12-16T17:09:34Z → 2026-12-16T17:11:48Z)

- candidates seen: 0
- verified: 39
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 7 of 183 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 60.5; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 89 admitted.
9. Links failing verification: 78 DEAD, 30 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 25 (2026-12-16T18:44:13Z → 2026-12-16T18:55:40Z)

- candidates seen: 3976
- verified: 60
- admitted: 144
- rejected: 174
- new titles discovered: academic specialist, advocacy coordinator after school programming, ai content flexible hours, ai content production moderator, analyst gtm fp a, analyst information security, applied ai architect cyber specialist, applied ai researcher, braze messaging specialist, business development representative, business systems analyst, career exposures coordinator k, cash applications specialist, content evaluator bilingual french and english flexible hours, controls specialist security grc, creative, creative artworker production designer, credentialing licensing coordinator philippines, customer supply chain coordinator, data reporting analyst, digital marketing specialist, elementary academic intervention specialist, english united states quality control specialist project lyra, english us podcast localization specialist, european portuguese creative ui and marketing linguist us based, french france multimedia content reviewer, global reward regulatory compliance and governance specialist, growth development representative, gtm strategy operations frontier, implementation specialist, information security analyst, litigation specialist, midlevel qa security analyst months octopus by rtg, non linguistic quality control specialists us timezone, outreach specialist cacp, portuguese brazil content operations specialist us, practice transformation specialist explorer, practice transformation specialist launch and practice performance py, producer content production, product management research
- new employers discovered: Conversational Real-time Agents Runway Studios, Audio Post
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 9 boards found among 63 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 48 employers in the database have never been crawled.
3. Companies not yet crawled: 48 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: academic specialist, advocacy coordinator after school programming, ai content flexible hours, ai content production moderator, analyst gtm fp a, analyst information security, applied ai architect cyber specialist, applied ai researcher, braze messaging specialist, business development representative, business systems analyst, career exposures coordinator k, cash applications specialist, content evaluator bilingual french and english flexible hours, controls specialist security grc, creative, creative artworker production designer, credentialing licensing coordinator philippines, customer supply chain coordinator, data reporting analyst, digital marketing specialist, elementary academic intervention specialist, english united states quality control specialist project lyra, english us podcast localization specialist, european portuguese creative ui and marketing linguist us based, french france multimedia content reviewer, global reward regulatory compliance and governance specialist, growth development representative, gtm strategy operations frontier, implementation specialist, information security analyst, litigation specialist, midlevel qa security analyst months octopus by rtg, non linguistic quality control specialists us timezone, outreach specialist cacp, portuguese brazil content operations specialist us, practice transformation specialist explorer, practice transformation specialist launch and practice performance py, producer content production, product management research, qa analyst mobile web content testing months extendable, security technology deployment specialist, sleeper sports team content curator, sleeper tiktok nfl team curator, video producer, working student content creation berlin german speaking.
5. Analytics/corporate over-production check: 13 of 273 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.8 vs freedom-professional 60.8; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 137 admitted.
9. Links failing verification: 80 DEAD, 85 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: boards-api.greenhouse.io, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 26 (2026-12-16T18:55:40Z → 2026-12-16T18:57:59Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 2 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 13 of 273 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.8 vs freedom-professional 60.8; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 137 admitted.
9. Links failing verification: 80 DEAD, 50 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: boards-api.greenhouse.io, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 27 (2026-12-16T18:57:59Z → 2026-12-16T18:59:57Z)

- candidates seen: 0
- verified: 50
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 13 of 273 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.8 vs freedom-professional 60.8; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 137 admitted.
9. Links failing verification: 80 DEAD, 32 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: boards-api.greenhouse.io, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 28 (2026-12-16T18:59:57Z → 2026-12-16T19:01:20Z)

- candidates seen: 0
- verified: 32
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 13 of 273 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.8 vs freedom-professional 60.8; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 137 admitted.
9. Links failing verification: 80 DEAD, 32 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: boards-api.greenhouse.io, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, vhr-pbs.wd115.myworkdayjobs.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 29 (2026-12-16T19:15:49Z → 2026-12-16T19:19:29Z)

- candidates seen: 2295
- verified: 60
- admitted: 97
- rejected: 196
- new titles discovered: avp programming producer, business intelligence analyst, client experience coordinator wine spirits, community engagement specialist reddit, educational lesson writer, freelance writer, immediate start visual arts enrichment specialist mott haven elementary, legal analyst operations automation, marketing specialist amazon us, medical writer market access, music coordinator, nfl social coordinator, operations analyst enterprise, people technology analyst germany, practice test content editor physics, pre production assembly kit coordinator, process development engineering opportunities, seo content editor ai search aeo, youtube community specialist online education
- new employers discovered: The NFL Media, The NFL Digital Media
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 2 employers in the database have never been crawled.
3. Companies not yet crawled: 2 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: avp programming producer, business intelligence analyst, client experience coordinator wine spirits, community engagement specialist reddit, educational lesson writer, freelance writer, immediate start visual arts enrichment specialist mott haven elementary, legal analyst operations automation, marketing specialist amazon us, medical writer market access, music coordinator, nfl social coordinator, operations analyst enterprise, people technology analyst germany, practice test content editor physics, pre production assembly kit coordinator, process development engineering opportunities, seo content editor ai search aeo, youtube community specialist online education.
5. Analytics/corporate over-production check: 14 of 316 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 58.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 161 admitted.
9. Links failing verification: 80 DEAD, 55 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 30 (2026-12-16T19:19:29Z → 2026-12-16T19:22:02Z)

- candidates seen: 0
- verified: 55
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 2 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 14 of 316 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 58.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 161 admitted.
9. Links failing verification: 80 DEAD, 31 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 31 (2026-12-16T19:22:02Z → 2026-12-16T19:23:20Z)

- candidates seen: 0
- verified: 31
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 14 of 316 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 58.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 161 admitted.
9. Links failing verification: 80 DEAD, 31 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 32 (2026-12-16T19:23:20Z → 2026-12-16T19:24:37Z)

- candidates seen: 0
- verified: 31
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 14 of 316 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 58.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 161 admitted.
9. Links failing verification: 80 DEAD, 31 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 33 (2026-12-17T07:13:43Z → 2026-12-17T07:20:19Z)

- candidates seen: 10764
- verified: 60
- admitted: 273
- rejected: 369
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 55 of 63 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 516 employers in the database have never been crawled.
3. Companies not yet crawled: 516 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 15 of 316 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 58.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 163 admitted.
9. Links failing verification: 80 DEAD, 155 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 34 (2026-12-17T07:20:19Z → 2026-12-17T07:25:01Z)

- candidates seen: 2823
- verified: 60
- admitted: 89
- rejected: 242
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 416 employers in the database have never been crawled.
3. Companies not yet crawled: 416 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 15 of 317 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.1 vs freedom-professional 58.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 165 admitted.
9. Links failing verification: 79 DEAD, 163 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 35 (2026-12-17T07:25:01Z → 2026-12-17T07:29:33Z)

- candidates seen: 1922
- verified: 60
- admitted: 43
- rejected: 114
- new titles discovered: it security specialist, safety operations, social audience producer
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 316 employers in the database have never been crawled.
3. Companies not yet crawled: 316 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: it security specialist, safety operations, social audience producer.
5. Analytics/corporate over-production check: 16 of 335 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.8 vs freedom-professional 57.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 171 admitted.
9. Links failing verification: 80 DEAD, 143 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 36 (2026-12-17T07:29:33Z → 2026-12-17T07:32:27Z)

- candidates seen: 1503
- verified: 60
- admitted: 64
- rejected: 91
- new titles discovered: booking coordination specialist entry level, booking coordinator no experience needed, client coordination specialist travel destinations, content marketing editor, entry level customer travel coordinator online, fully client service vacation coordinator, general application production, growth specialist, hotel reservation specialist, join our editorial talent community, luxury travel specialist, maintenance storeroom coordinator mon fri days, marketing technology specialist, master data management analyst, online entry level scheduling coordinator, online event travel coordinator entry level, scheduling coordinator work from home training provided, science research curriculum integration specialist, staff writer culture lifestyle, travel booking specialist hotels resorts, vacation planning specialist
- new employers discovered: Versus Media
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 217 employers in the database have never been crawled.
3. Companies not yet crawled: 217 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: booking coordination specialist entry level, booking coordinator no experience needed, client coordination specialist travel destinations, content marketing editor, entry level customer travel coordinator online, fully client service vacation coordinator, general application production, growth specialist, hotel reservation specialist, join our editorial talent community, luxury travel specialist, maintenance storeroom coordinator mon fri days, marketing technology specialist, master data management analyst, online entry level scheduling coordinator, online event travel coordinator entry level, scheduling coordinator work from home training provided, science research curriculum integration specialist, staff writer culture lifestyle, travel booking specialist hotels resorts, vacation planning specialist.
5. Analytics/corporate over-production check: 17 of 378 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 198 admitted.
9. Links failing verification: 80 DEAD, 151 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 37 (2026-12-17T07:32:27Z → 2026-12-17T07:35:11Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 1 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 117 employers in the database have never been crawled.
3. Companies not yet crawled: 117 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 17 of 378 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 198 admitted.
9. Links failing verification: 80 DEAD, 113 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 38 (2026-12-17T07:35:11Z → 2026-12-17T07:37:25Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 17 employers in the database have never been crawled.
3. Companies not yet crawled: 17 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 17 of 378 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 198 admitted.
9. Links failing verification: 80 DEAD, 76 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 39 (2026-12-17T07:37:25Z → 2026-12-17T07:39:56Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 1
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 17 of 378 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.7; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 198 admitted.
9. Links failing verification: 81 DEAD, 46 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 40 (2026-12-17T08:05:13Z → 2026-12-17T08:09:08Z)

- candidates seen: 3650
- verified: 60
- admitted: 90
- rejected: 261
- new titles discovered: account coordinator paid search, account development representative canada, analyst capital markets intelligence and crm, b b customer onboarding success specialist, client development specialist, compliance analyst night shift pacific time, content editor, cro specialist, general expression of interest neo research, member of technical staff search quality analyst, merchandise coordinator, network installation specialist journeyman, network specialist launch team, operations analyst us government, product support specialist pacific mountain time, production designer, public policy coordinator, rms systems specialist, rotational analyst leadership development program, site reliability operations analyst commercial, site reliability operations analyst legal, software support analyst
- new employers discovered: Paid Media, Critical Media, Freelance Social Media
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 3 employers in the database have never been crawled.
3. Companies not yet crawled: 3 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: account coordinator paid search, account development representative canada, analyst capital markets intelligence and crm, b b customer onboarding success specialist, client development specialist, compliance analyst night shift pacific time, content editor, cro specialist, general expression of interest neo research, member of technical staff search quality analyst, merchandise coordinator, network installation specialist journeyman, network specialist launch team, operations analyst us government, product support specialist pacific mountain time, production designer, public policy coordinator, rms systems specialist, rotational analyst leadership development program, site reliability operations analyst commercial, site reliability operations analyst legal, software support analyst.
5. Analytics/corporate over-production check: 24 of 433 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 231 admitted.
9. Links failing verification: 88 DEAD, 68 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 41 (2026-12-17T08:09:08Z → 2026-12-17T08:12:16Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 3 employers without one; posting text fetched for 1 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 24 of 433 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 230 admitted.
9. Links failing verification: 88 DEAD, 48 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 42 (2026-12-17T08:12:16Z → 2026-12-17T08:14:03Z)

- candidates seen: 0
- verified: 48
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 24 of 433 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 230 admitted.
9. Links failing verification: 88 DEAD, 41 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 43 (2026-12-17T08:14:03Z → 2026-12-17T08:15:32Z)

- candidates seen: 0
- verified: 41
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 24 of 433 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 58.1; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 230 admitted.
9. Links failing verification: 88 DEAD, 40 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 44 (2026-12-17T08:50:55Z → 2026-12-17T09:02:31Z)

- candidates seen: 2424
- verified: 60
- admitted: 83
- rejected: 145
- new titles discovered: activity specialist, ai research resident, alumni career services coordinator, applied operations, occupancy specialist euclid hill villa, recovery specialist, regional marketing specialist ny nj ma dmv, resident services coordinator, social media producer commerce, stock coordinator flatiron women s, stock coordinator nolita women s, stock coordinator west village men s, strategy operations analyst, surveillance analyst, writer
- new employers discovered: JOB DESCRIPTION 
 FOX News Media, About Jomboy Media, MLB Media, At Jomboy Media
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 7 boards found among 78 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 34 employers in the database have never been crawled.
3. Companies not yet crawled: 34 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: activity specialist, ai research resident, alumni career services coordinator, applied operations, occupancy specialist euclid hill villa, recovery specialist, regional marketing specialist ny nj ma dmv, resident services coordinator, social media producer commerce, stock coordinator flatiron women s, stock coordinator nolita women s, stock coordinator west village men s, strategy operations analyst, surveillance analyst, writer.
5. Analytics/corporate over-production check: 25 of 455 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 204 admitted.
9. Links failing verification: 88 DEAD, 62 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 45 (2026-12-17T09:02:31Z → 2026-12-17T09:04:58Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 4 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 25 of 455 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 204 admitted.
9. Links failing verification: 88 DEAD, 40 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 46 (2026-12-17T09:04:58Z → 2026-12-17T09:06:20Z)

- candidates seen: 0
- verified: 40
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 25 of 455 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 204 admitted.
9. Links failing verification: 88 DEAD, 38 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 47 (2026-12-17T09:06:20Z → 2026-12-17T09:07:40Z)

- candidates seen: 0
- verified: 38
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 25 of 455 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.6; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 204 admitted.
9. Links failing verification: 88 DEAD, 38 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com.


### Iteration 48 (2026-12-17T09:08:16Z → 2026-12-17T09:11:09Z)

- candidates seen: 14216
- verified: 60
- admitted: 434
- rejected: 725
- new titles discovered: appointment setter booking hotels, college admissions writing instructor, entry level booking reservations advisor, join keywords talent community freelance subtitle translator qc sdh cc, online hotel booker no experience needed, seasonal stylist flatiron men s, seasonal stylist flatiron women s, stylist bloomingdales roosevelt field, stylist nolita men s, stylist nolita women s, stylist west village men s, stylist west village women s, talent community, talent community general application, talent program and events strategist, talent strategist
- new employers discovered: Localization Experts Keywords Studios
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 55 of 63 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 705 employers in the database have never been crawled.
3. Companies not yet crawled: 705 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: appointment setter booking hotels, college admissions writing instructor, entry level booking reservations advisor, join keywords talent community freelance subtitle translator qc sdh cc, online hotel booker no experience needed, seasonal stylist flatiron men s, seasonal stylist flatiron women s, stylist bloomingdales roosevelt field, stylist nolita men s, stylist nolita women s, stylist west village men s, stylist west village women s, talent community, talent community general application, talent program and events strategist, talent strategist.
5. Analytics/corporate over-production check: 25 of 472 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 214 admitted.
9. Links failing verification: 88 DEAD, 283 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 49 (2026-12-17T09:11:09Z → 2026-12-17T09:13:03Z)

- candidates seen: 4819
- verified: 60
- admitted: 158
- rejected: 425
- new titles discovered: join our talent pipeline, law school admissions consultant, wildcard exceptional talent
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 1 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 585 employers in the database have never been crawled.
3. Companies not yet crawled: 585 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: join our talent pipeline, law school admissions consultant, wildcard exceptional talent.
5. Analytics/corporate over-production check: 25 of 477 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 215 admitted.
9. Links failing verification: 87 DEAD, 328 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 50 (2026-12-17T09:13:03Z → 2026-12-17T09:15:11Z)

- candidates seen: 2204
- verified: 60
- admitted: 36
- rejected: 179
- new titles discovered: seasonal stylist retail
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 465 employers in the database have never been crawled.
3. Companies not yet crawled: 465 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: seasonal stylist retail.
5. Analytics/corporate over-production check: 25 of 482 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 216 admitted.
9. Links failing verification: 87 DEAD, 303 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, vhr-pbs.wd115.myworkdayjobs.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com.


### Iteration 51 (2026-12-17T09:15:11Z → 2026-12-17T09:16:46Z)

- candidates seen: 2127
- verified: 60
- admitted: 16
- rejected: 120
- new titles discovered: ecommerce analyst forecasting planning, join our talent network, qa integrations analyst, stylist manhattan
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 345 employers in the database have never been crawled.
3. Companies not yet crawled: 345 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: ecommerce analyst forecasting planning, join our talent network, qa integrations analyst, stylist manhattan.
5. Analytics/corporate over-production check: 26 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 221 admitted.
9. Links failing verification: 87 DEAD, 272 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 52 (2026-12-17T09:16:46Z → 2026-12-17T09:18:13Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 225 employers in the database have never been crawled.
3. Companies not yet crawled: 225 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 26 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 221 admitted.
9. Links failing verification: 87 DEAD, 237 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 53 (2026-12-17T09:18:13Z → 2026-12-17T09:19:44Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 1
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 105 employers in the database have never been crawled.
3. Companies not yet crawled: 105 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 26 of 493 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 220 admitted.
9. Links failing verification: 88 DEAD, 206 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 54 (2026-12-17T09:19:44Z → 2026-12-17T09:20:52Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 26 of 493 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 60.0 vs freedom-professional 55.9; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 220 admitted.
9. Links failing verification: 88 DEAD, 179 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 55 (2026-12-17T10:03:15Z → 2026-12-17T10:08:36Z)

- candidates seen: 13328
- verified: 60
- admitted: 359
- rejected: 667
- new titles discovered: ad solutions producer
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 714 employers in the database have never been crawled.
3. Companies not yet crawled: 714 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: ad solutions producer.
5. Analytics/corporate over-production check: 28 of 492 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 253 admitted.
9. Links failing verification: 88 DEAD, 219 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 56 (2026-12-17T10:08:36Z → 2026-12-17T10:10:23Z)

- candidates seen: 4795
- verified: 60
- admitted: 163
- rejected: 424
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 604 employers in the database have never been crawled.
3. Companies not yet crawled: 604 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 28 of 493 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 254 admitted.
9. Links failing verification: 87 DEAD, 269 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 57 (2026-12-17T10:10:23Z → 2026-12-17T10:15:16Z)

- candidates seen: 3636
- verified: 60
- admitted: 55
- rejected: 200
- new titles discovered: ai native talent partner
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 494 employers in the database have never been crawled.
3. Companies not yet crawled: 494 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: ai native talent partner.
5. Analytics/corporate over-production check: 28 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 254 admitted.
9. Links failing verification: 87 DEAD, 261 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 58 (2026-12-17T10:15:16Z → 2026-12-17T10:18:01Z)

- candidates seen: 2222
- verified: 60
- admitted: 32
- rejected: 182
- new titles discovered: home visitor
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 384 employers in the database have never been crawled.
3. Companies not yet crawled: 384 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: home visitor.
5. Analytics/corporate over-production check: 28 of 495 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 254 admitted.
9. Links failing verification: 87 DEAD, 241 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 59 (2026-12-17T10:18:01Z → 2026-12-17T10:19:25Z)

- candidates seen: 650
- verified: 60
- admitted: 0
- rejected: 41
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 274 employers in the database have never been crawled.
3. Companies not yet crawled: 274 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 28 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 253 admitted.
9. Links failing verification: 88 DEAD, 207 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 60 (2026-12-17T10:19:25Z → 2026-12-17T10:20:53Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 164 employers in the database have never been crawled.
3. Companies not yet crawled: 164 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 28 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 253 admitted.
9. Links failing verification: 88 DEAD, 179 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 61 (2026-12-17T10:20:53Z → 2026-12-17T10:22:00Z)

- candidates seen: 41
- verified: 60
- admitted: 5
- rejected: 5
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 54 employers in the database have never been crawled.
3. Companies not yet crawled: 54 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 28 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 253 admitted.
9. Links failing verification: 88 DEAD, 155 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 62 (2026-12-17T10:22:00Z → 2026-12-17T10:23:16Z)

- candidates seen: 0
- verified: 60
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 28 of 494 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.7 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 253 admitted.
9. Links failing verification: 88 DEAD, 132 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 63 (2026-12-17T10:23:52Z → 2026-12-17T10:25:57Z)

- candidates seen: 879
- verified: 60
- admitted: 51
- rejected: 66
- new titles discovered: dc operations supervisor, field support specialist, office services specialist, office services specialist on call, soc analyst
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 8 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 0 employers in the database have never been crawled.
3. Companies not yet crawled: 0 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: dc operations supervisor, field support specialist, office services specialist, office services specialist on call, soc analyst.
5. Analytics/corporate over-production check: 29 of 503 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.9 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 254 admitted.
9. Links failing verification: 88 DEAD, 142 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 64 (2026-12-22T07:35:43Z → 2026-12-22T07:59:27Z)

- candidates seen: 16482
- verified: 60
- admitted: 469
- rejected: 868
- new titles discovered: analyst benefits total rewards, embedded user researcher month ftc, uat coordinator
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 5 boards found among 120 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 329 employers in the database have never been crawled.
3. Companies not yet crawled: 329 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: analyst benefits total rewards, embedded user researcher month ftc, uat coordinator.
5. Analytics/corporate over-production check: 29 of 510 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.4 vs freedom-professional 55.2; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 255 admitted.
9. Links failing verification: 97 DEAD, 341 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 65 (2026-12-22T07:59:27Z → 2026-12-22T08:09:08Z)

- candidates seen: 4561
- verified: 59
- admitted: 129
- rejected: 393
- new titles discovered: implementation analyst
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 1 boards found among 35 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 328 employers in the database have never been crawled.
3. Companies not yet crawled: 328 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: implementation analyst.
5. Analytics/corporate over-production check: 30 of 516 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 258 admitted.
9. Links failing verification: 98 DEAD, 373 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 66 (2026-12-22T08:09:08Z → 2026-12-22T08:16:20Z)

- candidates seen: 1493
- verified: 59
- admitted: 14
- rejected: 123
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 328 employers in the database have never been crawled.
3. Companies not yet crawled: 328 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 514 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 256 admitted.
9. Links failing verification: 102 DEAD, 330 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.entertainmentcareers.net, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 67 (2026-12-22T08:16:20Z → 2026-12-22T08:20:50Z)

- candidates seen: 2131
- verified: 59
- admitted: 1
- rejected: 146
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 318 employers in the database have never been crawled.
3. Companies not yet crawled: 318 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 512 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 255 admitted.
9. Links failing verification: 106 DEAD, 291 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 68 (2026-12-22T08:20:50Z → 2026-12-22T08:23:39Z)

- candidates seen: 28
- verified: 59
- admitted: 0
- rejected: 5
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 297 employers in the database have never been crawled.
3. Companies not yet crawled: 297 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 509 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 253 admitted.
9. Links failing verification: 110 DEAD, 254 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com, leftrighttv.com.


### Iteration 69 (2026-12-22T08:23:39Z → 2026-12-22T08:26:35Z)

- candidates seen: 41
- verified: 59
- admitted: 5
- rejected: 10
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 297 employers in the database have never been crawled.
3. Companies not yet crawled: 297 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 29 of 506 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 251 admitted.
9. Links failing verification: 114 DEAD, 230 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 70 (2026-12-23T11:23:02Z → 2026-12-23T11:54:26Z)

- candidates seen: 126
- verified: 60
- admitted: 4
- rejected: 11
- new titles discovered: buying merchandising ai analyst, office services coordinator, programmer streaming video operations
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 1 boards found among 150 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 1118 employers in the database have never been crawled.
3. Companies not yet crawled: 1118 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: buying merchandising ai analyst, office services coordinator, programmer streaming video operations.
5. Analytics/corporate over-production check: 30 of 517 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 256 admitted.
9. Links failing verification: 114 DEAD, 240 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 71 (2026-12-23T11:54:26Z → 2026-12-23T12:00:41Z)

- candidates seen: 27
- verified: 59
- admitted: 4
- rejected: 4
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 948 employers in the database have never been crawled.
3. Companies not yet crawled: 948 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 517 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 257 admitted.
9. Links failing verification: 115 DEAD, 241 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 72 (2026-12-23T12:00:41Z → 2026-12-23T12:03:21Z)

- candidates seen: 0
- verified: 59
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 778 employers in the database have never been crawled.
3. Companies not yet crawled: 778 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 517 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 257 admitted.
9. Links failing verification: 115 DEAD, 241 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, vhr-pbs.wd115.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 73 (2026-12-23T12:03:21Z → 2026-12-23T12:05:50Z)

- candidates seen: 0
- verified: 59
- admitted: 0
- rejected: 2
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 608 employers in the database have never been crawled.
3. Companies not yet crawled: 608 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 516 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 257 admitted.
9. Links failing verification: 117 DEAD, 244 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 74 (2026-12-23T12:05:50Z → 2026-12-23T12:08:33Z)

- candidates seen: 12129
- verified: 59
- admitted: 284
- rejected: 480
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 438 employers in the database have never been crawled.
3. Companies not yet crawled: 438 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 516 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 257 admitted.
9. Links failing verification: 117 DEAD, 301 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 75 (2026-12-23T12:08:33Z → 2026-12-23T12:17:56Z)

- candidates seen: 7205
- verified: 59
- admitted: 239
- rejected: 615
- new titles discovered: committee support specialist affiliations committee, logistics coordinator, non linguistic quality control specialists us canada mexico peru colombia central america caribbean
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 268 employers in the database have never been crawled.
3. Companies not yet crawled: 268 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: committee support specialist affiliations committee, logistics coordinator, non linguistic quality control specialists us canada mexico peru colombia central america caribbean.
5. Analytics/corporate over-production check: 30 of 521 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 258 admitted.
9. Links failing verification: 117 DEAD, 336 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, vhr-pbs.wd115.myworkdayjobs.com, rfcuny.wd108.myworkdayjobs.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com.


### Iteration 76 (2026-12-23T12:17:56Z → 2026-12-23T12:21:33Z)

- candidates seen: 302
- verified: 59
- admitted: 2
- rejected: 38
- new employers discovered: About Smashbox Studios Smashbox Studios
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 256 employers in the database have never been crawled.
3. Companies not yet crawled: 256 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 521 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 258 admitted.
9. Links failing verification: 118 DEAD, 299 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 77 (2026-12-23T12:21:33Z → 2026-12-23T12:23:57Z)

- candidates seen: 0
- verified: 59
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 1 employers without one; posting text fetched for 0 of 10 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 255 employers in the database have never been crawled.
3. Companies not yet crawled: 255 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 30 of 521 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 258 admitted.
9. Links failing verification: 118 DEAD, 270 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 78 (2026-12-23T15:04:04Z → 2026-12-23T15:37:14Z)

- candidates seen: 155
- verified: 7
- admitted: 13
- rejected: 16
- new titles discovered: dean coordinator advanced math science, digital producer
- new employers discovered: Events Academic Partners Media, CEO Roundtables Academic Partners Media
- why this iteration expanded: first sweep of this run over all watched employers; board probe: 0 boards found among 151 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 285 employers in the database have never been crawled.
3. Companies not yet crawled: 285 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: dean coordinator advanced math science, digital producer.
5. Analytics/corporate over-production check: 27 of 512 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 248 admitted.
9. Links failing verification: 138 DEAD, 142 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 79 (2026-12-23T15:37:14Z → 2026-12-23T15:37:38Z)

- candidates seen: 0
- verified: 0
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 2 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 255 employers in the database have never been crawled.
3. Companies not yet crawled: 255 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 27 of 512 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 248 admitted.
9. Links failing verification: 138 DEAD, 142 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com, radicalmedia.com.


### Iteration 80 (2026-12-23T15:37:38Z → 2026-12-23T15:37:42Z)

- candidates seen: 0
- verified: 0
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 255 employers in the database have never been crawled.
3. Companies not yet crawled: 255 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 27 of 512 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 248 admitted.
9. Links failing verification: 138 DEAD, 142 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 81 (2026-12-23T15:37:42Z → 2026-12-23T15:37:48Z)

- candidates seen: 0
- verified: 0
- admitted: 0
- rejected: 0
- why this iteration expanded: previous round admitted new jobs; continuing employer + title expansion; board probe: 0 boards found among 0 employers without one; posting text fetched for 0 of 9 title-only rows

**Self-critique:**

1. Underrepresented families: none - all families have >=3 admitted jobs.
2. Source types not yet exhausted: 255 employers in the database have never been crawled.
3. Companies not yet crawled: 255 (see companies_to_watch.csv, check_status=not_checked).
4. New titles this iteration: none.
5. Analytics/corporate over-production check: 27 of 512 admitted jobs are analyst/ops-titled - acceptable.
6. Generic-title risk inside entertainment employers: mitigated by crawling whole boards rather than title-searching only.
7. Film-proximity vs acting freedom: mean score of film-side families 59.5 vs freedom-professional 55.3; the model is not over-rewarding film proximity.
8. Flexible professional alternatives: 248 admitted.
9. Links failing verification: 138 DEAD, 142 still UNCERTAIN above score 55.
10. Blocked or inaccessible sources needing an alternate route: apply.workable.com, api.smartrecruiters.com, condenast.wd5.myworkdayjobs.com, www.a24films.com, runwayml.com, www.nytimes.com, www.idealist.org, www.linkedin.com, netflix.com, aetv.com, sonypictures.com, lionsgate.com, roku.com, tubitv.com, fubo.tv, killerfilms.com, cineticmedia.com, protozoa.com, topic.com, anonymouscontent.com, imagine-entertainment.com, bigbeachfilms.com, planbent.com, sugar23.com, impactpartnersfilm.com.


### Iteration 82 (2026-12-23T15:49:00Z → 2026-12-23T16:08:00Z)

- candidates seen: 0
- verified: 716
- admitted: 641
- rejected: 0
- why this iteration expanded: re-read of 423 job boards after fixing the duplicate check, which had merged different jobs at one employer when they shared company text

**Self-critique:**

Workday boards answered 429 and were left for the next run. Candidate count was not recorded for this pass.



## Searches executed

Total distinct queries (excluding board probes, summarised below): **157**

| # | iter | channel | query | results | new |
|---|------|---------|-------|---------|-----|
| 1 | 1 | websearch | development coordinator OR development assistant film television New York [greenhouse/lever/ashby] | 10 | 10 |
| 2 | 1 | websearch | production coordinator New York full time staff studio [greenhouse/lever/ashby/workable] | 10 | 10 |
| 3 | 1 | websearch | AI video producer generative AI creative content producer New York [ATS domains] | 10 | 10 |
| 4 | 1 | websearch | research associate remote entry level 2026 media culture research [ATS domains] | 10 | 10 |
| 5 | 1 | websearch | "development assistant" OR "creative development" entertainment studio New York hiring [ATS domains] | 10 | 10 |
| 6 | 1 | websearch | content researcher OR archival researcher OR story researcher documentary New York job [ATS domains] | 10 | 10 |
| 7 | 1 | websearch | "development coordinator" OR "development assistant" film television jobs New York 2026 [open web] | 7 | 7 |
| 8 | 1 | direct_http | probe: 15 representative ATS/careers/aggregator hosts | 15 | 15 |
| 9 | 2 | websearch | development coordinator scripted television production company New York apply 2026 [open web] | 6 | 6 |
| 10 | 2 | websearch | "production coordinator" OR "production associate" jobs New York media company careers page [Workday/iCIMS/Jobvite/SmartRecruiters] | 10 | 10 |
| 11 | 2 | websearch | development coordinator OR development associate OR programming coordinator television network New York [Workday/SmartRecruiters] | 10 | 10 |
| 12 | 2 | websearch | "35-hour work week" OR "35 hours per week" coordinator OR associate New York nonprofit museum job 2026 [open web] | 8 | 8 |
| 13 | 2 | websearch | talent agency assistant OR coordinator New York agency trainee entertainment apply [open web] | 9 | 9 |
| 14 | 2 | websearch | post production coordinator OR VFX production coordinator New York studio job opening [open web] | 8 | 8 |
| 15 | 2 | websearch | Industrial Color Production Coordinator AI-driven production New York apply [open web] | 7 | 7 |
| 16 | 2 | websearch | creative producer OR content coordinator OR AI creative jobs New York startup [ATS domains] | 10 | 10 |
| 17 | 3 | websearch | remote research assistant OR knowledge management OR documentation specialist full time hiring flexible [ATS domains] | 10 | 10 |
| 18 | 3 | websearch | editorial assistant OR content coordinator New York publishing media full time entry level [ATS domains] | 10 | 10 |
| 19 | 3 | websearch | film programming assistant OR programming coordinator OR film series coordinator New York cinema festival job [open web] | 6 | 6 |
| 20 | 3 | websearch | "script reader" OR "story analyst" OR "coverage" freelance staff remote job 2026 production company [open web] | 10 | 10 |
| 21 | 3 | websearch | A24 careers open positions New York coordinator assistant [open web] | 8 | 8 |
| 22 | 3 | websearch | unscripted development coordinator OR development researcher production company New York hiring 2026 [open web] | 6 | 6 |
| 23 | 3 | websearch | A24 coordinator assistant job application [greenhouse] | 10 | 10 |
| 24 | 3 | websearch | film nonprofit New York program coordinator OR programs associate OR education coordinator hiring [ATS domains] | 10 | 10 |
| 25 | 4 | websearch | AI trainer OR AI evaluator OR data quality analyst remote full time salaried hiring writing research [ATS domains] | 10 | 10 |
| 26 | 4 | websearch | animation production coordinator OR virtual production coordinator New York job opening 2026 [ATS domains] | 10 | 10 |
| 27 | 4 | websearch | production finance coordinator OR production accountant assistant OR film finance analyst New York studio [ATS domains] | 10 | 10 |
| 28 | 4 | websearch | trend researcher OR cultural insights OR strategist research associate New York agency job [ATS domains] | 10 | 10 |
| 29 | 4 | websearch | documentary production coordinator OR archival producer OR research coordinator New York documentary company job [ATS domains] | 10 | 10 |
| 30 | 4 | websearch | creative technologist OR interactive developer OR immersive experience coordinator New York three.js webgl job [ATS domains] | 10 | 10 |
| 31 | 5 | websearch | casting assistant OR casting coordinator New York full time job opening [ATS domains] | 10 | 10 |
| 32 | 5 | websearch | library archives assistant OR archives coordinator New York 35 hours union full time 2026 [ATS domains] | 10 | 10 |
| 33 | 5 | websearch | content operations coordinator OR content associate remote 2026 media streaming company hiring [ATS domains] | 10 | 10 |
| 34 | 5 | websearch | Vice OR Vox OR Topic OR Story Syndicate OR Blumhouse development coordinator producer job New York [ATS domains] | 10 | 10 |
| 35 | 5 | websearch | "research coordinator" OR "research associate" New York hybrid 2026 hiring institute foundation policy [ATS domains] | 10 | 10 |
| 36 | 5 | websearch | Runway OR Captions OR Luma OR Moonvalley creative jobs New York generative video studio hiring [ATS domains] | 10 | 10 |
| 37 | 5 | websearch | studio operations coordinator OR entertainment research analyst New York streaming content insights job 2026 [ATS domains] | 10 | 10 |
| 38 | 5 | websearch | remote writer OR content writer full time 2026 hiring flexible schedule no nights weekends [ATS domains] | 10 | 10 |
| 39 | 11 | websearch | development coordinator film television New York | 10 | 0 |
| 40 | 11 | websearch | production coordinator New York studio 2026 | 10 | 0 |
| 41 | 11 | websearch | research associate remote United States media entertainment | 10 | 0 |
| 42 | 11 | websearch | generative AI video creative associate New York | 10 | 0 |
| 43 | 11 | websearch | editorial assistant New York magazine publisher | 10 | 0 |
| 44 | 11 | websearch | content coordinator remote podcast documentary | 10 | 0 |
| 45 | 11 | websearch | script coordinator OR story coordinator OR development assistant New York production company | 10 | 0 |
| 46 | 11 | websearch | documentary production company New York associate producer coordinator jobs | 10 | 0 |
| 47 | 11 | websearch | museum OR nonprofit OR foundation research coordinator New York 35 hours | 10 | 0 |
| 48 | 11 | websearch | AI video startup creative producer generalist New York in-office | 10 | 0 |
| 49 | 11 | websearch | streaming network acquisitions coordinator OR programming coordinator New York | 10 | 0 |
| 50 | 11 | websearch | remote research analyst knowledge management documentation coordinator United States entry level | 10 | 0 |
| 51 | 11 | websearch | film distribution company New York coordinator acquisitions OR marketing OR festival | 10 | 0 |
| 52 | 11 | websearch | remote content writer OR researcher full-time 4-day work week United States | 10 | 0 |
| 53 | 11 | websearch | talent management OR casting company New York coordinator assistant jobs | 10 | 0 |
| 54 | 11 | websearch | post production coordinator New York full-time staff | 10 | 0 |
| 55 | 25 | websearch | university research center New York research assistant | 10 | 0 |
| 56 | 25 | websearch | ai content creator New York | 10 | 0 |
| 57 | 25 | websearch | nonprofit research institute New York research associate | 10 | 0 |
| 58 | 25 | websearch | ai content creator remote | 10 | 0 |
| 59 | 25 | websearch | public university foundation New York program coordinator | 10 | 0 |
| 60 | 25 | websearch | generative ai creator New York | 10 | 0 |
| 61 | 25 | websearch | digital publisher New York editorial assistant | 10 | 0 |
| 62 | 25 | websearch | generative ai creator remote | 10 | 0 |
| 63 | 25 | websearch | newsroom research assistant New York | 10 | 0 |
| 64 | 25 | websearch | ai video producer New York | 10 | 0 |
| 65 | 25 | websearch | book publisher editorial assistant New York | 10 | 0 |
| 66 | 25 | websearch | ai video producer remote | 10 | 0 |
| 67 | 25 | websearch | remote nonprofit coordinator United States | 10 | 0 |
| 68 | 25 | websearch | ai video creator New York | 10 | 0 |
| 69 | 25 | websearch | open knowledge nonprofit remote program coordinator | 10 | 0 |
| 70 | 25 | websearch | ai video creator remote | 10 | 0 |
| 71 | 29 | websearch | ai creative associate New York | 10 | 0 |
| 72 | 29 | websearch | production coordinator New York | 10 | 0 |
| 73 | 29 | websearch | content coordinator New York | 10 | 0 |
| 74 | 29 | websearch | development assistant New York | 10 | 0 |
| 75 | 29 | websearch | research associate New York | 10 | 0 |
| 76 | 29 | websearch | remote research associate | 10 | 0 |
| 77 | 29 | websearch | ai creative associate remote | 10 | 0 |
| 78 | 29 | websearch | production associate New York | 10 | 0 |
| 79 | 29 | websearch | content coordinator remote | 10 | 0 |
| 80 | 29 | websearch | development assistant remote | 10 | 0 |
| 81 | 29 | websearch | research associate remote | 10 | 0 |
| 82 | 29 | websearch | remote writer | 10 | 0 |
| 83 | 29 | websearch | generative media associate New York | 10 | 0 |
| 84 | 29 | websearch | production assistant New York | 10 | 0 |
| 85 | 29 | websearch | content associate New York | 10 | 0 |
| 86 | 29 | websearch | development coordinator New York | 10 | 0 |
| 87 | 33 | websearch | generative media associate remote | 10 | 0 |
| 88 | 33 | websearch | production office coordinator New York | 10 | 0 |
| 89 | 33 | websearch | content associate remote | 10 | 0 |
| 90 | 33 | websearch | development coordinator remote | 10 | 0 |
| 91 | 33 | websearch | research assistant New York | 10 | 0 |
| 92 | 33 | websearch | project coordinator New York | 10 | 0 |
| 93 | 33 | websearch | creative ai specialist New York | 10 | 0 |
| 94 | 33 | websearch | studio production coordinator New York | 10 | 0 |
| 95 | 33 | websearch | editorial coordinator New York | 10 | 0 |
| 96 | 33 | websearch | development associate New York | 10 | 0 |
| 97 | 33 | websearch | research assistant remote | 10 | 0 |
| 98 | 33 | websearch | project coordinator remote | 10 | 0 |
| 99 | 33 | websearch | creative ai specialist remote | 10 | 0 |
| 100 | 33 | websearch | production management assistant New York | 10 | 0 |
| 101 | 33 | websearch | editorial coordinator remote | 10 | 0 |
| 102 | 33 | websearch | development associate remote | 10 | 0 |
| 103 | 40 | websearch | creative producer New York | 10 | 0 |
| 104 | 40 | websearch | ai production associate New York | 10 | 0 |
| 105 | 40 | websearch | admin coordinator New York | 10 | 0 |
| 106 | 40 | websearch | creative producer remote | 10 | 0 |
| 107 | 40 | websearch | video content coordinator New York | 10 | 0 |
| 108 | 40 | websearch | advisement career specialist New York | 10 | 0 |
| 109 | 40 | websearch | coordinator of data and evaluation New York | 10 | 0 |
| 110 | 40 | websearch | physical production assistant New York | 10 | 0 |
| 111 | 40 | websearch | ai content New York | 10 | 0 |
| 112 | 40 | websearch | safety operations New York | 10 | 0 |
| 113 | 40 | websearch | creative development assistant New York | 10 | 0 |
| 114 | 40 | websearch | ai content production moderator New York | 10 | 0 |
| 115 | 40 | websearch | safety operations remote | 10 | 0 |
| 116 | 40 | websearch | content researcher New York | 10 | 0 |
| 117 | 40 | websearch | ai development editor New York | 10 | 0 |
| 118 | 40 | websearch | c2c internship coordinator New York | 10 | 0 |
| 119 | 44 | websearch | casting assistant New York | 10 | 0 |
| 120 | 44 | websearch | casting coordinator New York | 10 | 0 |
| 121 | 44 | websearch | talent coordinator New York fashion OR modeling OR production | 10 | 0 |
| 122 | 44 | websearch | showroom coordinator New York fashion | 10 | 0 |
| 123 | 44 | websearch | sample coordinator New York fashion shoot | 10 | 0 |
| 124 | 44 | websearch | photo studio coordinator New York | 10 | 0 |
| 125 | 44 | websearch | fashion production coordinator New York shoot | 10 | 0 |
| 126 | 44 | websearch | studio coordinator New York creative | 10 | 0 |
| 127 | 44 | websearch | admissions assistant New York | 10 | 0 |
| 128 | 44 | websearch | membership services coordinator New York | 10 | 0 |
| 129 | 44 | websearch | library assistant New York | 10 | 0 |
| 130 | 44 | websearch | exam proctor OR test center administrator New York | 10 | 0 |
| 131 | 44 | websearch | recruiting coordinator interview scheduling New York | 10 | 0 |
| 132 | 44 | websearch | receptionist New York | 10 | 0 |
| 133 | 44 | websearch | dog walker New York W-2 employee | 10 | 0 |
| 134 | 63 | websearch | casting associate New York | 10 | 0 |
| 135 | 63 | websearch | talent coordinator modeling agency New York | 10 | 0 |
| 136 | 63 | websearch | photo studio production assistant New York fashion | 10 | 0 |
| 137 | 63 | websearch | sample coordinator fashion New York | 10 | 0 |
| 138 | 63 | websearch | showroom coordinator New York | 10 | 0 |
| 139 | 63 | websearch | model booking assistant New York | 10 | 0 |
| 140 | 63 | websearch | enrollment coordinator New York | 10 | 0 |
| 141 | 63 | websearch | membership coordinator New York | 10 | 0 |
| 142 | 63 | websearch | admissions coordinator New York school | 10 | 0 |
| 143 | 63 | websearch | front desk coordinator New York office | 10 | 0 |
| 144 | 63 | websearch | leasing agent apartment showings New York | 10 | 0 |
| 145 | 63 | websearch | exam proctor test center New York | 10 | 0 |
| 146 | 63 | websearch | dog walker New York part-time | 10 | 0 |
| 147 | 63 | websearch | member services associate New York museum | 10 | 0 |
| 148 | 64 | boards | casting assistant paid job New York | 10 | 0 |
| 149 | 64 | boards | production office coordinator New York | 10 | 0 |
| 150 | 64 | boards | casting office assistant New York crew job | 10 | 0 |
| 151 | 64 | boards | production assistant fashion shoot New York paid | 10 | 0 |
| 152 | 64 | boards | casting assistant New York | 10 | 0 |
| 153 | 64 | boards | casting coordinator New York | 10 | 0 |
| 154 | 64 | boards | wardrobe assistant New York | 10 | 0 |
| 155 | 64 | boards | production coordinator New York job | 10 | 0 |
| 156 | 64 | boards | talent assistant New York | 10 | 0 |
| 157 | 64 | boards | studio assistant photo shoot New York | 10 | 0 |

## ATS board probes

Employers whose own websites could not be reached were looked up directly on the public ATS board APIs, using slugs built from the full company name. A board was accepted only if the ATS reported a matching company name, or (for ATSs that report no name) the slug was an exact rendering of the whole company name and the board had openings. One-word names are flagged as unconfirmed.

- probes sent: **7730**; boards that exist: **91**
- boards accepted as belonging to the employer: **69**

| employer | ATS | slug | identity |
|----------|-----|------|----------|
| AKQA | greenhouse | akqa | unconfirmed (one-word name) |
| Active Theory | lever | activetheory | matched |
| Anomaly | lever | anomaly | matched |
| Array Education | greenhouse | arrayeducation | matched |
| Asphalt Green | greenhouse | asphaltgreen | matched |
| Axios | greenhouse | axios | unconfirmed (one-word name) |
| Black Forest Labs | ashby | black-forest-labs | matched |
| Business of Fashion | greenhouse | businessoffashion | matched |
| CB Insights | greenhouse | cbinsights | matched |
| Classical Charter Schools | lever | classicalcharterschools | matched |
| Code and Theory | greenhouse | codeandtheory | matched |
| Code for America | greenhouse | codeforamerica | matched |
| Crunchyroll | greenhouse | crunchyroll | matched |
| Cuyana | greenhouse | cuyana | unconfirmed (one-word name) |
| Democracy Prep Public Schools | greenhouse | democracypreppublicschools | matched |
| Descript | greenhouse | descript | matched |
| EMARKETER | greenhouse | emarketer | matched |
| Epic Games | greenhouse | epicgames | matched |
| Everlane | greenhouse | everlane | matched |
| Glossier | greenhouse | glossier | matched |
| Grist | greenhouse | grist | unconfirmed (one-word name) |
| Handshake | ashby | handshake | matched |
| Hearst | greenhouse | hearst | unconfirmed (one-word name) |
| HeyGen | greenhouse | heygen | unconfirmed (one-word name) |
| Ideogram | ashby | ideogram | matched |
| Industrious | ashby | industrious | matched |
| Instrument | lever | instrument | matched |
| Johannes Leonardo | greenhouse | johannesleonardo | matched |
| Labelbox | greenhouse | labelbox | matched |
| Luminate | greenhouse | luminate | matched |
| Mercor | ashby | mercor | unconfirmed (one-word name) |
| Morning Consult | ashby | morningconsult | matched |
| Mother New York | lever | mothernewyork | matched |
| Mozilla Foundation | greenhouse | mozillafoundation | matched |
| Mux | ashby | mux | unconfirmed (one-word name) |
| NORC at the University of Chicago | workable | norc-at-the-university-of-chicago | matched |
| Ogilvy | greenhouse | ogilvy | unconfirmed (one-word name) |
| OpusClip | ashby | opusclip | matched |
| Photoroom | ashby | photoroom | matched |
| Pika | ashby | pika | unconfirmed (one-word name) |
| Powerhouse Arts | greenhouse | powerhousearts | matched |
| Practising Law Institute | greenhouse | practisinglawinstitute | matched |
| Prep for Prep | greenhouse | prepforprep | matched |
| Project Healthy Minds Corporation | lever | project-healthy-minds | matched |
| Prolific | greenhouse | prolific | matched |
| Public Agenda | workable | public-agenda | matched |
| Reformation | greenhouse | reformation | matched |
| Runway | ashby | runway | unconfirmed (one-word name) |
| Scale AI | greenhouse | scaleai | matched |
| Semafor | greenhouse | semafor | matched |
| Snorkel AI | greenhouse | snorkelai | matched |
| Soho House | workable | sohohouse | matched |
| Stylus | ashby | stylus | unconfirmed (one-word name) |
| Suno | ashby | suno | unconfirmed (one-word name) |
| Super LTD | workable | super | unconfirmed (one-word name) |
| Surge AI | ashby | surge-ai | matched |
| Synthesia | ashby | synthesia | matched |
| Teach for All | greenhouse | teachforall | matched |
| The City | workable | city | unconfirmed (one-word name) |
| The Gersh Agency | greenhouse | thegershagency | matched |
| The Information | workable | information | matched |
| The Marshall Project | greenhouse | themarshallproject | matched |
| The Mill | greenhouse | mill | unconfirmed (one-word name) |
| Turing | greenhouse | turing | unconfirmed (one-word name) |
| United Talent Agency | ashby | united-talent-agency | matched |
| Unity | workable | unity | unconfirmed (one-word name) |
| Veronica Beard | greenhouse | veronicabeard | matched |
| Wistia | ashby | wistia | unconfirmed (one-word name) |
| Zeta Charter Schools | greenhouse | zetacharterschools | matched |

Boards that exist under a guessed slug but were **rejected** as belonging to a different company (or unverifiable):

- `ashby:community-preservation-corporation` — employer=Community Preservation Corporation; board_name=; jobs=4
- `ashby:framestore` — employer=Framestore; board_name=; jobs=0
- `greenhouse:aimeleondore` — employer=Aime Leon Dore; board_name=Aimé Leon Dore; jobs=-1
- `greenhouse:boldcharterschool` — employer=Bold Charter School; board_name=Everbold; jobs=-1
- `greenhouse:convene` — employer=Convene; board_name=Convene Hospitality Group; jobs=-1
- `greenhouse:handshake` — employer=Handshake; board_name=Pioneer Consulting; jobs=-1
- `greenhouse:hellomonday` — employer=Hello Monday; board_name=HELLOMONDAY/DEPT®; jobs=-1
- `greenhouse:propublica` — employer=Pro Publica; board_name=ProPublica; jobs=-1
- `greenhouse:rga` — employer=R/GA; board_name=R/GA Careers Page; jobs=-1
- `greenhouse:robinhood` — employer=Robin Hood; board_name=Robinhood; jobs=-1
- `greenhouse:sponsorsforeducationalopportunity` — employer=Sponsors for Educational Opportunity; board_name=SEO (Sponsors for Educational Opportunity); jobs=-1
- `greenhouse:super` — employer=Super LTD; board_name=Super Technologies; jobs=-1
- `greenhouse:tubi` — employer=Tubi; board_name=Archrival Agents | Tubi; jobs=-1
- `lever:nielsen` — employer=Nielsen; board_name=; jobs=0
- `workable:34th-street-partnership` — employer=34th Street Partnership; board_name=Percolate; jobs=0
- `workable:34thstreetpartnership` — employer=34th Street Partnership; board_name=Percolate; jobs=0
- `workable:54-below` — employer=54 Below; board_name=lindos imperial hotel; jobs=0
- `workable:54below` — employer=54 Below; board_name=lindos imperial hotel; jobs=0
- `workable:67th-precinct-clergy-council` — employer=67th Precinct Clergy Council; board_name=Atcom S.A.; jobs=4
- `workable:67thprecinctclergycouncil` — employer=67th Precinct Clergy Council; board_name=Atcom S.A.; jobs=4
- `workable:70-faces-media` — employer=70 Faces Media; board_name=Isobar / iProspect; jobs=0
- `workable:70facesmedia` — employer=70 Faces Media; board_name=Isobar / iProspect; jobs=0

## Sources and their status

| domain | status | detail | last checked |
|--------|--------|--------|--------------|
| 3arts.com | blocked_network |  | 2026-12-22T08:26:35Z |
| a3artistsagency.com | blocked_network |  | 2026-12-22T08:26:35Z |
| aetv.com | blocked_network |  | 2026-12-22T08:26:35Z |
| alkemy-x.com | blocked_network |  | 2026-12-23T12:23:57Z |
| all3media.com | blocked_network |  | 2026-12-17T10:23:16Z |
| amazon.jobs | blocked_network |  | 2026-12-23T12:23:57Z |
| amcn.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-23T15:37:48Z |
| anonymouscontent.com | blocked_network |  | 2026-12-22T08:26:35Z |
| apple.com | blocked_network |  | 2026-12-23T12:23:57Z |
| apply.workable.com | blocked_network |  | 2026-12-23T15:37:48Z |
| arcadeedit.com | blocked_network |  | 2026-12-23T12:23:57Z |
| area17.com | blocked_network |  | 2026-12-22T08:26:35Z |
| arkmedia.net | blocked_network |  | 2026-12-23T12:23:57Z |
| artclass.com | blocked_network |  | 2026-12-17T10:23:16Z |
| artistsfirst.com | blocked_network |  | 2026-12-23T12:23:57Z |
| artjail.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| ats.rippling.com | blocked_network |  | 2026-12-23T12:23:57Z |
| audacy.com | blocked_network |  | 2026-12-23T12:23:57Z |
| augenblickstudios.com | blocked_network |  | 2026-12-23T12:23:57Z |
| bam.org | blocked_network |  | 2026-12-22T08:26:35Z |
| banijay.com | blocked_network |  | 2026-12-17T10:23:16Z |
| bbdo.com | blocked_network |  | 2026-12-23T12:23:57Z |
| bettymaecasting.com | blocked_network |  | 2026-12-23T12:23:57Z |
| bigbeachfilms.com | blocked_network |  | 2026-12-23T12:23:57Z |
| bigspaceship.com | blocked_network |  | 2026-12-23T12:23:57Z |
| biscuitfilmworks.com | blocked_network |  | 2026-12-17T10:23:16Z |
| blacklist.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| bleeckerstreetmedia.com | blocked_network |  | 2026-12-23T12:23:57Z |
| bricartsmedia.bamboohr.com | blocked_network |  | 2026-12-23T12:23:57Z |
| bricartsmedia.org | blocked_network |  | 2026-12-22T08:26:35Z |
| buchwald.com | blocked_network |  | 2026-12-22T08:26:35Z |
| buck.co | blocked_network |  | 2026-12-22T08:26:35Z |
| businessinsider.com | blocked_network |  | 2026-12-22T08:26:35Z |
| caa.com | blocked_network |  | 2026-12-22T08:26:35Z |
| captions.ai | blocked_network |  | 2026-12-23T12:23:57Z |
| careers-audacy.icims.com | blocked_network |  | 2026-12-23T15:37:48Z |
| careers.cookunity.com | blocked_network |  | 2026-12-23T12:23:57Z |
| cartuna.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| chelseapictures.com | blocked_network |  | 2026-12-23T12:23:57Z |
| chimneygroup.com | blocked_network |  | 2026-12-23T12:23:57Z |
| cineticmedia.com | blocked_network |  | 2026-12-22T08:26:35Z |
| company3.com | blocked_network |  | 2026-12-17T10:23:16Z |
| concordiastudio.com | blocked_network |  | 2026-12-22T08:26:35Z |
| condenast.com | blocked_network |  | 2026-12-23T12:23:57Z |
| condenast.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-23T15:37:48Z |
| cosmostreet.com | blocked_network |  | 2026-12-23T12:23:57Z |
| criterion.com | blocked_network |  | 2026-12-23T12:23:57Z |
| cuny.jobs | blocked_network |  | 2026-12-23T15:37:48Z |
| dctvny.org | blocked_network |  | 2026-12-23T12:23:57Z |
| disguise.one | blocked_network |  | 2026-12-23T12:23:57Z |
| disney.com | blocked_network |  | 2026-12-23T12:23:57Z |
| doomsdayentertainment.com | blocked_network |  | 2026-12-23T12:23:57Z |
| dowjones.wd1.myworkdayjobs.com | blocked_network |  | 2026-12-23T15:37:48Z |
| droga5.com | blocked_network |  | 2026-12-23T12:23:57Z |
| eyelinestudios.com | blocked_network |  | 2026-12-22T08:26:35Z |
| fieldofvision.org | blocked_network |  | 2026-12-22T08:26:35Z |
| finalcut.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| firelightmedia.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| flawlessai.com | blocked_network |  | 2026-12-17T10:23:16Z |
| forrester.com | blocked_network |  | 2026-12-22T08:26:35Z |
| fox.wd1.myworkdayjobs.com | blocked_network |  | 2026-12-23T12:23:57Z |
| frame.io | blocked_network |  | 2026-12-22T08:26:35Z |
| framestore.com | blocked_network |  | 2026-12-22T08:26:35Z |
| framestore.recruitee.com | blocked_network |  | 2026-12-23T12:23:57Z |
| fremantle.com | blocked_network |  | 2026-12-17T10:23:16Z |
| fubo.tv | blocked_network |  | 2026-12-22T08:26:35Z |
| goldcrestpost.com | blocked_network |  | 2026-12-17T10:23:16Z |
| grandview.la | blocked_network |  | 2026-12-22T08:26:35Z |
| gut.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| gwcnyc.com | blocked_network |  | 2026-12-17T10:23:16Z |
| hellomonday.com | blocked_network |  | 2026-12-22T08:26:35Z |
| higgsfield.ai | blocked_network |  | 2026-12-23T12:23:57Z |
| hornetinc.com | blocked_network |  | 2026-12-23T12:23:57Z |
| hugeinc.com | blocked_network |  | 2026-12-22T08:26:35Z |
| hungryman.com | blocked_network |  | 2026-12-23T12:23:57Z |
| iconoclast.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| ifcfilms.com | blocked_network |  | 2026-12-23T12:23:57Z |
| iheartmedia.com | blocked_network |  | 2026-12-23T12:23:57Z |
| imagine-entertainment.com | blocked_network |  | 2026-12-17T10:23:16Z |
| impactpartnersfilm.com | blocked_network |  | 2026-12-23T12:23:57Z |
| impossiblecasting.com | blocked_network |  | 2026-12-23T12:23:57Z |
| innovativeartists.com | blocked_network |  | 2026-12-22T08:26:35Z |
| invisible.co | blocked_network |  | 2026-12-17T10:23:16Z |
| ipsos.com | blocked_network |  | 2026-12-22T08:26:35Z |
| itvamerica.com | blocked_network |  | 2026-12-17T10:23:16Z |
| jigsawprods.com | blocked_network |  | 2026-12-23T12:23:57Z |
| job-boards.eu.greenhouse.io | blocked_network |  | 2026-12-23T12:23:57Z |
| jobs.apple.com | blocked_network |  | 2026-12-23T15:37:48Z |
| kantar.com | blocked_network |  | 2026-12-23T12:23:57Z |
| killerfilms.com | blocked_network |  | 2026-12-23T12:23:57Z |
| kinolorber.com | blocked_network |  | 2026-12-23T12:23:57Z |
| krea.ai | blocked_network |  | 2026-12-17T10:23:16Z |
| leftrighttv.com | blocked_network |  | 2026-12-23T12:23:57Z |
| leonardo.ai | blocked_network |  | 2026-12-23T12:23:57Z |
| lightiron.com | blocked_network |  | 2026-12-23T12:23:57Z |
| lionsgate.com | blocked_network |  | 2026-12-22T08:26:35Z |
| liontv.com | blocked_network |  | 2026-12-23T12:23:57Z |
| luxmc.com | blocked_network |  | 2026-12-23T12:23:57Z |
| mackcut.com | blocked_network |  | 2026-12-23T12:23:57Z |
| magpictures.com | blocked_network |  | 2026-12-23T12:23:57Z |
| mark43.com | blocked_network |  | 2026-12-23T12:23:57Z |
| matadorcontent.com | blocked_network |  | 2026-12-23T12:23:57Z |
| mediamonks.com | blocked_network |  | 2026-12-22T08:26:35Z |
| metaphysic.ai | blocked_network |  | 2026-12-23T12:23:57Z |
| metrograph.com | blocked_network |  | 2026-12-23T12:23:57Z |
| mjz.com | blocked_network |  | 2026-12-23T12:23:57Z |
| moma.org | blocked_network |  | 2026-12-17T07:39:56Z |
| moonvalley.com | blocked_network |  | 2026-12-23T12:23:57Z |
| mottopictures.com | blocked_network |  | 2026-12-23T12:23:57Z |
| movingimage.us | blocked_network |  | 2026-12-22T08:26:35Z |
| mpcvfx.com | blocked_network |  | 2026-12-23T12:23:57Z |
| mssngpeces.com | blocked_network |  | 2026-12-23T12:23:57Z |
| neonrated.com | blocked_network |  | 2026-12-11T04:12:53Z |
| netflix.com | blocked_network |  | 2026-12-22T08:26:35Z |
| niceshoes.com | blocked_network |  | 2026-12-23T12:23:57Z |
| nielsen.com | blocked_network |  | 2026-12-22T08:26:35Z |
| nutopia.com | blocked_network |  | 2026-12-23T12:23:57Z |
| nyc.gov | blocked_network |  | 2026-12-22T08:26:35Z |
| nypl.org | blocked_network |  | 2026-12-17T07:39:56Z |
| nypublicradio.org | blocked_network |  | 2026-12-23T12:23:57Z |
| nytimes.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-23T15:37:48Z |
| objectandanimal.com | blocked_network |  | 2026-12-23T12:23:57Z |
| optimistinc.com | blocked_network |  | 2026-12-23T12:23:57Z |
| oscilloscope.net | blocked_network |  | 2026-12-23T12:23:57Z |
| paramount.com | blocked_network |  | 2026-12-23T12:23:57Z |
| parkpictures.com | blocked_network |  | 2026-12-23T12:23:57Z |
| part2pictures.com | blocked_network |  | 2026-12-23T12:23:57Z |
| pewresearch.org | blocked_network |  | 2026-12-22T08:26:35Z |
| phosphenefx.com | blocked_network |  | 2026-12-23T12:23:57Z |
| planbent.com | blocked_network |  | 2026-12-23T12:23:57Z |
| pmc.com | blocked_network |  | 2026-12-23T12:23:57Z |
| poly.cam | blocked_network |  | 2026-12-17T10:23:16Z |
| postworks.com | blocked_network |  | 2026-12-23T12:23:57Z |
| prettybird.co | blocked_network |  | 2026-12-17T10:23:16Z |
| preymaker.com | blocked_network |  | 2026-12-23T12:23:57Z |
| protozoa.com | blocked_network |  | 2026-12-23T12:23:57Z |
| psyop.com | blocked_network |  | 2026-12-22T08:26:35Z |
| puck.news | blocked_network |  | 2026-12-22T08:26:35Z |
| radicalmedia.com | blocked_network |  | 2026-12-17T10:23:16Z |
| rand.org | blocked_network |  | 2026-12-22T08:26:35Z |
| rangemp.com | blocked_network |  | 2026-12-22T08:26:35Z |
| respeecher.com | blocked_network |  | 2026-12-17T10:23:16Z |
| rga.com | blocked_network |  | 2026-12-22T08:26:35Z |
| riffrafffilms.tv | blocked_network |  | 2026-12-23T12:23:57Z |
| roku.com | blocked_network |  | 2026-12-22T08:26:35Z |
| runwayml.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='runwayml.com', port=443): Max retries exceeded with url: / (Caused by Pro | 2026-09-06T13:43:03Z |
| shadevfx.com | blocked_network |  | 2026-12-23T12:23:57Z |
| sharpentertainment.com | blocked_network |  | 2026-12-23T12:23:57Z |
| showofforce.com | blocked_network |  | 2026-12-23T12:23:57Z |
| signaturetheatre.org | blocked_network |  | 2026-12-23T15:37:48Z |
| silverspoonanimation.com | blocked_network |  | 2026-12-23T12:23:57Z |
| siriusxm.com | blocked_network |  | 2026-12-23T12:23:57Z |
| smugglersite.com | blocked_network |  | 2026-12-17T10:23:16Z |
| sonypictures.com | blocked_network |  | 2026-12-23T12:23:57Z |
| sparksandhoney.com | blocked_network |  | 2026-12-23T12:23:57Z |
| spline.design | blocked_network |  | 2026-12-23T12:23:57Z |
| stationfilm.com | blocked_network |  | 2026-12-23T12:23:57Z |
| storysyndicate.com | blocked_network |  | 2026-12-23T12:23:57Z |
| sugar23.com | blocked_network |  | 2026-12-23T12:23:57Z |
| superprime.com | blocked_network |  | 2026-12-23T12:23:57Z |
| talosfilms.com | blocked_network |  | 2026-12-23T12:23:57Z |
| telseyandco.com | blocked_network |  | 2026-12-17T07:39:56Z |
| theatlantic.com | blocked_network |  | 2026-12-23T12:23:57Z |
| thefuturelaboratory.com | blocked_network |  | 2026-12-23T12:23:57Z |
| themill.com | blocked_network |  | 2026-12-11T04:12:53Z |
| themolecule.com | blocked_network |  | 2026-12-23T12:23:57Z |
| titmouse.net | blocked_network |  | 2026-12-22T08:26:35Z |
| toolofna.com | blocked_network |  | 2026-12-23T12:23:57Z |
| topic.com | blocked_network |  | 2026-12-23T12:23:57Z |
| tribecafilm.com | blocked_network |  | 2026-12-17T10:23:16Z |
| trulyoriginal.com | blocked_network |  | 2026-12-17T10:23:16Z |
| tubitv.com | blocked_network |  | 2026-12-11T04:12:53Z |
| umusic.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-23T15:37:48Z |
| uniondocs.org | blocked_network |  | 2026-12-23T12:23:57Z |
| unioneditorial.com | blocked_network |  | 2026-12-17T10:23:16Z |
| untitledent.com | blocked_network |  | 2026-12-22T08:26:35Z |
| veronicabeard.com | blocked_network |  | 2026-12-23T12:23:57Z |
| vimeo.com | blocked_network |  | 2026-12-23T12:23:57Z |
| voxmedia.com | blocked_network |  | 2026-12-23T12:23:57Z |
| walltowall.co.uk | blocked_network |  | 2026-12-23T12:23:57Z |
| wbd.com | blocked_network |  | 2026-12-23T12:23:57Z |
| wk.com | blocked_network |  | 2026-12-23T12:23:57Z |
| wmeagency.com | blocked_network |  | 2026-12-22T08:26:35Z |
| wnet.org | blocked_network |  | 2026-12-23T12:23:57Z |
| wnet.wd1.myworkdayjobs.com | blocked_network |  | 2026-12-23T15:37:48Z |
| wonderdynamics.com | blocked_network |  | 2026-12-17T10:23:16Z |
| work.co | blocked_network |  | 2026-12-22T08:26:35Z |
| www.a24films.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.a24films.com', port=443): Max retries exceeded with url: / (Caused by | 2026-09-06T13:43:03Z |
| www.bam.org | blocked_network |  | 2026-12-23T12:23:57Z |
| www.businessinsider.com | blocked_network |  | 2026-12-23T12:23:57Z |
| www.codeandtheory.com | blocked_network |  | 2026-12-17T08:15:32Z |
| www.dancetheatreofharlem.org | blocked_network |  | 2026-12-23T15:37:48Z |
| www.idealist.org | blocked_network |  | 2026-12-23T12:23:57Z |
| www.jcrew.com | blocked_network |  | 2026-12-23T12:23:57Z |
| www.linkedin.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.linkedin.com', port=443): Max retries exceeded with url: / (Caused by | 2026-09-06T13:43:06Z |
| www.magendavidyeshivah.org | blocked_network |  | 2026-12-23T15:37:48Z |
| www.michaelkors.com | blocked_network |  | 2026-12-23T12:23:57Z |
| www.moma.org | blocked_network |  | 2026-12-23T12:23:57Z |
| www.nytimes.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.nytimes.com', port=443): Max retries exceeded with url: / (Caused by  | 2026-09-06T13:43:04Z |
| www.ogilvy.com | blocked_network |  | 2026-12-22T08:26:35Z |
| www.paycomonline.net | blocked_network |  | 2026-12-23T15:37:48Z |
| www.samsara.com | blocked_network |  | 2026-12-23T12:23:57Z |
| www.seedcommons.org | blocked_network |  | 2026-12-23T15:37:48Z |
| www.theory.com | blocked_network |  | 2026-12-23T12:23:57Z |
| www.warbyparker.com | blocked_network |  | 2026-12-23T12:23:57Z |
| xtr.com | blocked_network |  | 2026-12-23T12:23:57Z |
| yougov.com | blocked_network |  | 2026-12-22T08:26:35Z |
| api.smartrecruiters.com | blocked_robots |  | 2026-12-22T08:26:35Z |
| careers.ralphlauren.com | http_202 |  | 2026-12-23T12:23:57Z |
| www.weareroku.com | http_202 |  | 2026-12-23T12:23:57Z |
| api.ashbyhq.com | http_404 |  | 2026-12-23T15:37:48Z |
| api.lever.co | http_404 |  | 2026-12-23T15:37:48Z |
| boards-api.greenhouse.io | http_404 |  | 2026-12-23T15:37:48Z |
| ghettofilm.org | http_404 |  | 2026-12-23T12:23:57Z |
| www.hannahsenesh.org | http_404 |  | 2026-12-23T15:37:48Z |
| www.nyc.gov | http_404 |  | 2026-12-23T15:37:48Z |
| vhr-pbs.wd115.myworkdayjobs.com | http_422 |  | 2026-12-23T12:23:57Z |
| aliceandolivia.hire.trakstar.com | network_error |  | 2026-12-23T12:23:57Z |
| careers.siriusxm.com | network_error |  | 2026-12-23T15:37:48Z |
| numismatics.org | network_error |  | 2026-12-23T15:37:48Z |
| anthologyfilmarchives.org | ok |  | 2026-12-23T12:23:57Z |
| app.trinethire.com | ok |  | 2026-12-23T15:37:48Z |
| boards.greenhouse.io | ok |  | 2026-12-23T12:23:57Z |
| careers.paramount.com | ok |  | 2026-12-23T15:37:48Z |
| careers.positivelypartners.org | ok |  | 2026-12-23T15:37:48Z |
| careers.pvh.com | ok |  | 2026-12-23T12:23:57Z |
| careers.tapestry.com | ok |  | 2026-12-23T12:23:57Z |
| centaurlabs.com | ok |  | 2026-12-23T12:23:57Z |
| communityroots.org | ok |  | 2026-12-23T15:37:48Z |
| deepdub.ai | ok |  | 2026-12-23T12:23:57Z |
| e4e.org | ok |  | 2026-12-23T15:37:48Z |
| entertainmentcareers.net | ok |  | 2026-12-23T12:23:57Z |
| filmforum.org | ok |  | 2026-12-23T12:23:57Z |
| harborpicturecompany.com | ok |  | 2026-12-23T12:23:57Z |
| irishartscenter.applytojob.com | ok |  | 2026-12-23T15:37:48Z |
| job-boards.greenhouse.io | ok |  | 2026-12-23T15:37:48Z |
| jobs.ashbyhq.com | ok |  | 2026-12-23T12:23:57Z |
| jobs.jobvite.com | ok |  | 2026-12-23T15:37:48Z |
| jobs.lever.co | ok |  | 2026-12-23T12:23:57Z |
| marcjacobs.applytojob.com | ok |  | 2026-12-23T12:23:57Z |
| nepgroup.com | ok |  | 2026-12-23T12:23:57Z |
| papercup.com | ok |  | 2026-12-23T12:23:57Z |
| pucknews.applytojob.com | ok |  | 2026-12-23T12:23:57Z |
| ragbone.applytojob.com | ok |  | 2026-12-23T12:23:57Z |
| rfcuny.wd108.myworkdayjobs.com | ok |  | 2026-12-23T12:23:57Z |
| rooftopfilms.com | ok |  | 2026-12-23T12:23:57Z |
| sundance.org | ok |  | 2026-12-23T12:23:57Z |
| thegotham.org | ok |  | 2026-12-23T12:23:57Z |
| tribecafilm.applytojob.com | ok |  | 2026-12-23T12:23:57Z |
| wonderdynamics.applytojob.com | ok |  | 2026-12-23T12:23:57Z |
| www.aimeleondore.com | ok |  | 2026-12-23T12:23:57Z |
| www.anthologyfilmarchives.org | ok |  | 2026-12-23T12:23:57Z |
| www.bellwetherstaffing.com | ok |  | 2026-12-23T12:23:57Z |
| www.disneycareers.com | ok |  | 2026-12-23T15:37:48Z |
| www.entertainmentcareers.net | ok |  | 2026-12-23T15:37:48Z |
| www.filmlinc.org | ok |  | 2026-12-23T12:23:57Z |
| www.ipsos.com | ok |  | 2026-12-23T12:23:57Z |
| www.mccorklecasting.com | ok |  | 2026-12-23T12:23:57Z |
| www.respeecher.com | ok |  | 2026-12-23T12:23:57Z |
| www.tapestry.com | ok |  | 2026-12-23T12:23:57Z |
| www.work.co | ok |  | 2026-12-23T12:23:57Z |

## Employer coverage

- employers in database: **1443**
- employers whose current openings were actually reached: **1349**
- status `board_found`: 1
- status `ok`: 1338
- status `rate_limited`: 10
- status `unresolved`: 94

## Job funnel

- DEAD: 138
- LIKELY_LIVE: 38
- LIVE_CONFIRMED: 888
- UNCERTAIN: 643
- tier REJECT: 848
- tier RESEARCH_ONLY: 352
- tier STRETCH: 198
- tier APPLY_GOOD_FIT: 174
- tier APPLY_NOW: 69
- tier PART_TIME: 66
