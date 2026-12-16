# Search log

Generated 2026-12-16T19:29:36Z.

## Run conditions — read this first

**Runs of 2026-12-11 and 2026-12-16** (iterations 6–32). This run had direct access to the public ATS job-board
APIs (Greenhouse, Lever, Ashby, Workable, Recruitee, Jobvite, iCIMS) plus eight Workday tenants and
Paylocity, after the network allowlist was extended for this purpose. Employer homepages and
careers sites on their own domains were still **not** reachable, so:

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



## Searches executed

Total distinct queries (excluding board probes, summarised below): **86**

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

## ATS board probes

Employers whose own websites could not be reached were looked up directly on the public ATS board APIs, using slugs built from the full company name. A board was accepted only if the ATS reported a matching company name, or (for ATSs that report no name) the slug was an exact rendering of the whole company name and the board had openings. One-word names are flagged as unconfirmed.

- probes sent: **2095**; boards that exist: **60**
- boards accepted as belonging to the employer: **52**

| employer | ATS | slug | identity |
|----------|-----|------|----------|
| AKQA | greenhouse | akqa | unconfirmed (one-word name) |
| Active Theory | lever | activetheory | matched |
| Anomaly | lever | anomaly | matched |
| Axios | greenhouse | axios | unconfirmed (one-word name) |
| Black Forest Labs | ashby | black-forest-labs | matched |
| Business of Fashion | greenhouse | businessoffashion | matched |
| CB Insights | greenhouse | cbinsights | matched |
| Code and Theory | greenhouse | codeandtheory | matched |
| Code for America | greenhouse | codeforamerica | matched |
| Crunchyroll | greenhouse | crunchyroll | matched |
| Descript | greenhouse | descript | matched |
| EMARKETER | greenhouse | emarketer | matched |
| Epic Games | greenhouse | epicgames | matched |
| Grist | greenhouse | grist | unconfirmed (one-word name) |
| Handshake | ashby | handshake | matched |
| Hearst | greenhouse | hearst | unconfirmed (one-word name) |
| HeyGen | greenhouse | heygen | unconfirmed (one-word name) |
| Ideogram | ashby | ideogram | matched |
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
| Prolific | greenhouse | prolific | matched |
| Public Agenda | workable | public-agenda | matched |
| Runway | ashby | runway | unconfirmed (one-word name) |
| Scale AI | greenhouse | scaleai | matched |
| Semafor | greenhouse | semafor | matched |
| Snorkel AI | greenhouse | snorkelai | matched |
| Stylus | ashby | stylus | unconfirmed (one-word name) |
| Suno | ashby | suno | unconfirmed (one-word name) |
| Super LTD | workable | super | unconfirmed (one-word name) |
| Surge AI | ashby | surge-ai | matched |
| Synthesia | ashby | synthesia | matched |
| The City | workable | city | unconfirmed (one-word name) |
| The Gersh Agency | greenhouse | thegershagency | matched |
| The Information | workable | information | matched |
| The Marshall Project | greenhouse | themarshallproject | matched |
| The Mill | greenhouse | mill | unconfirmed (one-word name) |
| Turing | greenhouse | turing | unconfirmed (one-word name) |
| United Talent Agency | ashby | united-talent-agency | matched |
| Unity | workable | unity | unconfirmed (one-word name) |
| Wistia | ashby | wistia | unconfirmed (one-word name) |

Boards that exist under a guessed slug but were **rejected** as belonging to a different company (or unverifiable):

- `ashby:framestore` — employer=Framestore; board_name=; jobs=0
- `greenhouse:handshake` — employer=Handshake; board_name=Pioneer Consulting; jobs=-1
- `greenhouse:hellomonday` — employer=Hello Monday; board_name=HELLOMONDAY/DEPT®; jobs=-1
- `greenhouse:rga` — employer=R/GA; board_name=R/GA Careers Page; jobs=-1
- `greenhouse:robinhood` — employer=Robin Hood; board_name=Robinhood; jobs=-1
- `greenhouse:super` — employer=Super LTD; board_name=Super Technologies; jobs=-1
- `greenhouse:tubi` — employer=Tubi; board_name=Archrival Agents | Tubi; jobs=-1
- `lever:nielsen` — employer=Nielsen; board_name=; jobs=0

## Sources and their status

| domain | status | detail | last checked |
|--------|--------|--------|--------------|
| 3arts.com | blocked_network |  | 2026-12-16T17:11:48Z |
| a3artistsagency.com | blocked_network |  | 2026-12-16T17:11:48Z |
| aetv.com | blocked_network |  | 2026-12-16T17:11:48Z |
| alkemy-x.com | blocked_network |  | 2026-12-16T17:11:48Z |
| all3media.com | blocked_network |  | 2026-12-16T17:11:48Z |
| amazon.jobs | blocked_network |  | 2026-12-16T17:11:48Z |
| amcn.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-16T19:24:37Z |
| anonymouscontent.com | blocked_network |  | 2026-12-16T17:11:48Z |
| anthologyfilmarchives.org | blocked_network |  | 2026-12-16T17:11:48Z |
| apple.com | blocked_network |  | 2026-12-16T17:11:48Z |
| apply.workable.com | blocked_network |  | 2026-12-16T19:24:37Z |
| arcadeedit.com | blocked_network |  | 2026-12-16T17:11:48Z |
| area17.com | blocked_network |  | 2026-12-16T17:11:48Z |
| arkmedia.net | blocked_network |  | 2026-12-16T17:11:48Z |
| artclass.com | blocked_network |  | 2026-12-16T17:11:48Z |
| artistsfirst.com | blocked_network |  | 2026-12-16T17:11:48Z |
| artjail.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| audacy.com | blocked_network |  | 2026-12-16T17:11:48Z |
| augenblickstudios.com | blocked_network |  | 2026-12-16T17:11:48Z |
| bam.org | blocked_network |  | 2026-12-16T17:11:48Z |
| banijay.com | blocked_network |  | 2026-12-16T17:11:48Z |
| bbdo.com | blocked_network |  | 2026-12-16T17:11:48Z |
| bettymaecasting.com | blocked_network |  | 2026-12-16T17:11:48Z |
| bigbeachfilms.com | blocked_network |  | 2026-12-16T17:11:48Z |
| bigspaceship.com | blocked_network |  | 2026-12-16T17:11:48Z |
| biscuitfilmworks.com | blocked_network |  | 2026-12-16T17:11:48Z |
| blacklist.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| bleeckerstreetmedia.com | blocked_network |  | 2026-12-16T17:11:48Z |
| bricartsmedia.org | blocked_network |  | 2026-12-16T17:11:48Z |
| buchwald.com | blocked_network |  | 2026-12-16T17:11:48Z |
| buck.co | blocked_network |  | 2026-12-16T17:11:48Z |
| businessinsider.com | blocked_network |  | 2026-12-16T17:11:48Z |
| caa.com | blocked_network |  | 2026-12-16T17:11:48Z |
| captions.ai | blocked_network |  | 2026-12-16T17:11:48Z |
| cartuna.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| centaurlabs.com | blocked_network |  | 2026-12-16T17:11:48Z |
| chelseapictures.com | blocked_network |  | 2026-12-16T17:11:48Z |
| chimneygroup.com | blocked_network |  | 2026-12-16T17:11:48Z |
| cineticmedia.com | blocked_network |  | 2026-12-16T17:11:48Z |
| company3.com | blocked_network |  | 2026-12-16T17:11:48Z |
| concordiastudio.com | blocked_network |  | 2026-12-16T17:11:48Z |
| condenast.com | blocked_network |  | 2026-12-16T17:11:48Z |
| cosmostreet.com | blocked_network |  | 2026-12-16T17:11:48Z |
| criterion.com | blocked_network |  | 2026-12-16T17:11:48Z |
| dctvny.org | blocked_network |  | 2026-12-16T17:11:48Z |
| deepdub.ai | blocked_network |  | 2026-12-16T17:11:48Z |
| disguise.one | blocked_network |  | 2026-12-16T17:11:48Z |
| disney.com | blocked_network |  | 2026-12-16T17:11:48Z |
| doomsdayentertainment.com | blocked_network |  | 2026-12-16T17:11:48Z |
| dowjones.wd1.myworkdayjobs.com | blocked_network |  | 2026-12-16T19:24:37Z |
| droga5.com | blocked_network |  | 2026-12-16T17:11:48Z |
| eyelinestudios.com | blocked_network |  | 2026-12-16T17:11:48Z |
| fieldofvision.org | blocked_network |  | 2026-12-16T17:11:48Z |
| filmforum.org | blocked_network |  | 2026-12-16T17:11:48Z |
| finalcut.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| firelightmedia.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| flawlessai.com | blocked_network |  | 2026-12-16T17:11:48Z |
| forrester.com | blocked_network |  | 2026-12-16T17:11:48Z |
| fox.wd1.myworkdayjobs.com | blocked_network |  | 2026-12-16T19:24:37Z |
| frame.io | blocked_network |  | 2026-12-16T17:11:48Z |
| framestore.com | blocked_network |  | 2026-12-16T17:11:48Z |
| fremantle.com | blocked_network |  | 2026-12-16T17:11:48Z |
| fubo.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| ghettofilm.org | blocked_network |  | 2026-12-16T17:11:48Z |
| goldcrestpost.com | blocked_network |  | 2026-12-16T17:11:48Z |
| grandview.la | blocked_network |  | 2026-12-16T17:11:48Z |
| gut.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| gwcnyc.com | blocked_network |  | 2026-12-16T17:11:48Z |
| harborpicturecompany.com | blocked_network |  | 2026-12-16T17:11:48Z |
| hellomonday.com | blocked_network |  | 2026-12-16T17:11:48Z |
| higgsfield.ai | blocked_network |  | 2026-12-16T17:11:48Z |
| hornetinc.com | blocked_network |  | 2026-12-16T17:11:48Z |
| hugeinc.com | blocked_network |  | 2026-12-16T17:11:48Z |
| hungryman.com | blocked_network |  | 2026-12-16T17:11:48Z |
| iconoclast.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| ifcfilms.com | blocked_network |  | 2026-12-16T17:11:48Z |
| iheartmedia.com | blocked_network |  | 2026-12-16T17:11:48Z |
| imagine-entertainment.com | blocked_network |  | 2026-12-16T17:11:48Z |
| impactpartnersfilm.com | blocked_network |  | 2026-12-16T17:11:48Z |
| impossiblecasting.com | blocked_network |  | 2026-12-16T17:11:48Z |
| innovativeartists.com | blocked_network |  | 2026-12-16T17:11:48Z |
| invisible.co | blocked_network |  | 2026-12-16T17:11:48Z |
| ipsos.com | blocked_network |  | 2026-12-16T17:11:48Z |
| itvamerica.com | blocked_network |  | 2026-12-16T17:11:48Z |
| jigsawprods.com | blocked_network |  | 2026-12-16T17:11:48Z |
| job-boards.eu.greenhouse.io | blocked_network |  | 2026-12-16T19:24:37Z |
| kantar.com | blocked_network |  | 2026-12-16T17:11:48Z |
| killerfilms.com | blocked_network |  | 2026-12-16T17:11:48Z |
| kinolorber.com | blocked_network |  | 2026-12-16T17:11:48Z |
| krea.ai | blocked_network |  | 2026-12-16T17:11:48Z |
| leftrighttv.com | blocked_network |  | 2026-12-16T17:11:48Z |
| leonardo.ai | blocked_network |  | 2026-12-16T17:11:48Z |
| lightiron.com | blocked_network |  | 2026-12-16T17:11:48Z |
| lionsgate.com | blocked_network |  | 2026-12-16T17:11:48Z |
| liontv.com | blocked_network |  | 2026-12-16T17:11:48Z |
| luxmc.com | blocked_network |  | 2026-12-16T17:11:48Z |
| mackcut.com | blocked_network |  | 2026-12-16T17:11:48Z |
| magpictures.com | blocked_network |  | 2026-12-16T17:11:48Z |
| matadorcontent.com | blocked_network |  | 2026-12-16T17:11:48Z |
| mediamonks.com | blocked_network |  | 2026-12-16T17:11:48Z |
| metaphysic.ai | blocked_network |  | 2026-12-16T17:11:48Z |
| metrograph.com | blocked_network |  | 2026-12-16T17:11:48Z |
| mjz.com | blocked_network |  | 2026-12-16T17:11:48Z |
| moma.org | blocked_network |  | 2026-12-16T17:11:48Z |
| moonvalley.com | blocked_network |  | 2026-12-16T17:11:48Z |
| mottopictures.com | blocked_network |  | 2026-12-16T17:11:48Z |
| movingimage.us | blocked_network |  | 2026-12-16T17:11:48Z |
| mpcvfx.com | blocked_network |  | 2026-12-16T17:11:48Z |
| mssngpeces.com | blocked_network |  | 2026-12-16T17:11:48Z |
| neonrated.com | blocked_network |  | 2026-12-11T04:12:53Z |
| nepgroup.com | blocked_network |  | 2026-12-16T17:11:48Z |
| netflix.com | blocked_network |  | 2026-12-16T17:11:48Z |
| niceshoes.com | blocked_network |  | 2026-12-16T17:11:48Z |
| nielsen.com | blocked_network |  | 2026-12-16T17:11:48Z |
| nutopia.com | blocked_network |  | 2026-12-16T17:11:48Z |
| nyc.gov | blocked_network |  | 2026-12-16T17:11:48Z |
| nypl.org | blocked_network |  | 2026-12-16T17:11:48Z |
| nypublicradio.org | blocked_network |  | 2026-12-16T17:11:48Z |
| nytimes.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-16T19:24:37Z |
| objectandanimal.com | blocked_network |  | 2026-12-16T17:11:48Z |
| optimistinc.com | blocked_network |  | 2026-12-16T17:11:48Z |
| oscilloscope.net | blocked_network |  | 2026-12-16T17:11:48Z |
| papercup.com | blocked_network |  | 2026-12-16T17:11:48Z |
| paramount.com | blocked_network |  | 2026-12-16T17:11:48Z |
| parkpictures.com | blocked_network |  | 2026-12-16T17:11:48Z |
| part2pictures.com | blocked_network |  | 2026-12-16T17:11:48Z |
| pewresearch.org | blocked_network |  | 2026-12-16T17:11:48Z |
| phosphenefx.com | blocked_network |  | 2026-12-16T17:11:48Z |
| planbent.com | blocked_network |  | 2026-12-16T17:11:48Z |
| pmc.com | blocked_network |  | 2026-12-16T17:11:48Z |
| poly.cam | blocked_network |  | 2026-12-16T17:11:48Z |
| postworks.com | blocked_network |  | 2026-12-16T17:11:48Z |
| prettybird.co | blocked_network |  | 2026-12-16T17:11:48Z |
| preymaker.com | blocked_network |  | 2026-12-16T17:11:48Z |
| protozoa.com | blocked_network |  | 2026-12-16T17:11:48Z |
| psyop.com | blocked_network |  | 2026-12-16T17:11:48Z |
| puck.news | blocked_network |  | 2026-12-16T17:11:48Z |
| radicalmedia.com | blocked_network |  | 2026-12-16T17:11:48Z |
| rand.org | blocked_network |  | 2026-12-16T17:11:48Z |
| rangemp.com | blocked_network |  | 2026-12-16T17:11:48Z |
| respeecher.com | blocked_network |  | 2026-12-16T17:11:48Z |
| rfcuny.wd108.myworkdayjobs.com | blocked_network |  | 2026-12-16T19:24:37Z |
| rga.com | blocked_network |  | 2026-12-16T17:11:48Z |
| riffrafffilms.tv | blocked_network |  | 2026-12-16T17:11:48Z |
| roku.com | blocked_network |  | 2026-12-16T17:11:48Z |
| rooftopfilms.com | blocked_network |  | 2026-12-16T17:11:48Z |
| runwayml.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='runwayml.com', port=443): Max retries exceeded with url: / (Caused by Pro | 2026-09-06T13:43:03Z |
| shadevfx.com | blocked_network |  | 2026-12-16T17:11:48Z |
| sharpentertainment.com | blocked_network |  | 2026-12-16T17:11:48Z |
| showofforce.com | blocked_network |  | 2026-12-16T17:11:48Z |
| silverspoonanimation.com | blocked_network |  | 2026-12-16T17:11:48Z |
| siriusxm.com | blocked_network |  | 2026-12-16T17:11:48Z |
| smugglersite.com | blocked_network |  | 2026-12-16T17:11:48Z |
| sonypictures.com | blocked_network |  | 2026-12-16T17:11:48Z |
| sparksandhoney.com | blocked_network |  | 2026-12-16T17:11:48Z |
| spline.design | blocked_network |  | 2026-12-16T17:11:48Z |
| stationfilm.com | blocked_network |  | 2026-12-16T17:11:48Z |
| storysyndicate.com | blocked_network |  | 2026-12-16T17:11:48Z |
| sugar23.com | blocked_network |  | 2026-12-16T17:11:48Z |
| sundance.org | blocked_network |  | 2026-12-16T17:11:48Z |
| superprime.com | blocked_network |  | 2026-12-16T17:11:48Z |
| talosfilms.com | blocked_network |  | 2026-12-16T17:11:48Z |
| telseyandco.com | blocked_network |  | 2026-12-16T17:11:48Z |
| theatlantic.com | blocked_network |  | 2026-12-16T17:11:48Z |
| thefuturelaboratory.com | blocked_network |  | 2026-12-16T17:11:48Z |
| thegotham.org | blocked_network |  | 2026-12-16T17:11:48Z |
| themill.com | blocked_network |  | 2026-12-11T04:12:53Z |
| themolecule.com | blocked_network |  | 2026-12-16T17:11:48Z |
| titmouse.net | blocked_network |  | 2026-12-16T17:11:48Z |
| toolofna.com | blocked_network |  | 2026-12-16T17:11:48Z |
| topic.com | blocked_network |  | 2026-12-16T17:11:48Z |
| tribecafilm.com | blocked_network |  | 2026-12-16T17:11:48Z |
| trulyoriginal.com | blocked_network |  | 2026-12-16T17:11:48Z |
| tubitv.com | blocked_network |  | 2026-12-11T04:12:53Z |
| umusic.wd5.myworkdayjobs.com | blocked_network |  | 2026-12-16T19:24:37Z |
| uniondocs.org | blocked_network |  | 2026-12-16T17:11:48Z |
| unioneditorial.com | blocked_network |  | 2026-12-16T17:11:48Z |
| untitledent.com | blocked_network |  | 2026-12-16T17:11:48Z |
| vimeo.com | blocked_network |  | 2026-12-16T17:11:48Z |
| voxmedia.com | blocked_network |  | 2026-12-16T17:11:48Z |
| walltowall.co.uk | blocked_network |  | 2026-12-16T17:11:48Z |
| wbd.com | blocked_network |  | 2026-12-16T17:11:48Z |
| wk.com | blocked_network |  | 2026-12-16T17:11:48Z |
| wmeagency.com | blocked_network |  | 2026-12-16T17:11:48Z |
| wnet.org | blocked_network |  | 2026-12-16T17:11:48Z |
| wonderdynamics.com | blocked_network |  | 2026-12-16T17:11:48Z |
| work.co | blocked_network |  | 2026-12-16T17:11:48Z |
| www.a24films.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.a24films.com', port=443): Max retries exceeded with url: / (Caused by | 2026-09-06T13:43:03Z |
| www.codeandtheory.com | blocked_network |  | 2026-12-16T19:24:37Z |
| www.entertainmentcareers.net | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.entertainmentcareers.net', port=443): Max retries exceeded with url:  | 2026-09-06T13:43:02Z |
| www.idealist.org | blocked_network |  | 2026-12-16T19:24:37Z |
| www.linkedin.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.linkedin.com', port=443): Max retries exceeded with url: / (Caused by | 2026-09-06T13:43:06Z |
| www.nytimes.com | blocked_network | network: ProxyError: HTTPSConnectionPool(host='www.nytimes.com', port=443): Max retries exceeded with url: / (Caused by  | 2026-09-06T13:43:04Z |
| www.ogilvy.com | blocked_network |  | 2026-12-16T19:24:37Z |
| xtr.com | blocked_network |  | 2026-12-16T17:11:48Z |
| yougov.com | blocked_network |  | 2026-12-16T17:11:48Z |
| api.smartrecruiters.com | blocked_robots |  | 2026-12-16T17:11:48Z |
| api.ashbyhq.com | http_404 |  | 2026-12-16T19:24:37Z |
| condenast.wd5.myworkdayjobs.com | http_422 |  | 2026-12-16T19:24:37Z |
| vhr-pbs.wd115.myworkdayjobs.com | http_422 |  | 2026-12-16T19:24:37Z |
| api.lever.co | ok |  | 2026-12-16T19:24:37Z |
| boards-api.greenhouse.io | ok |  | 2026-12-16T19:24:37Z |
| boards.greenhouse.io | ok |  | 2026-12-16T19:01:20Z |
| job-boards.greenhouse.io | ok |  | 2026-12-16T19:24:37Z |
| jobs.ashbyhq.com | ok |  | 2026-12-16T19:24:37Z |
| jobs.lever.co | ok |  | 2026-12-16T19:24:37Z |

## Employer coverage

- employers in database: **566**
- employers whose current openings were actually reached: **371**
- status `board_found`: 9
- status `ok`: 362
- status `unresolved`: 195

## Job funnel

- DEAD: 80
- LIKELY_LIVE: 6
- LIVE_CONFIRMED: 469
- UNCERTAIN: 44
- tier REJECT: 286
- tier RESEARCH_ONLY: 98
- tier STRETCH: 92
- tier APPLY_GOOD_FIT: 77
- tier PART_TIME: 24
- tier APPLY_NOW: 22
