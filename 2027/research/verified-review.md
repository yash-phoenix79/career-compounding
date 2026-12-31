# FORGE 2027 · Engineering evidence and delivery

1 January 2027 · [Download the searchable HTML and source ledger](https://raw.githubusercontent.com/yash-phoenix79/career-compounding/main/2027/research/Forge-2027.html) · [Weekly design brief](../weekly.md)

This review supersedes earlier job, salary and research claims where they conflict. The page numbers refer to the print edition.

## 1 · AI engineering worth shipping

> Design a system each week. Ship a product that tests your most important design decision. Keep the evidence together so another engineer can reproduce it.

### The strongest bet

Build a reputation for taking a messy business problem through design, AI integration, failure handling and release. [DoorDash India](https://job-boards.greenhouse.io/doordashindia/jobs/8411698) asks for AI tools throughout delivery. [SuperApp](https://job-boards.greenhouse.io/superapp/jobs/8829724002) explicitly expects independent testing of generated work. [Uber](https://jobs.uber.com/en/jobs/306242) connects design documents with incident ownership. These are observable expectations from selected teams. They do not establish a nationwide trend.

|Decision|What earns the next hour|
|---|---|
|Keep|Unaided coding and design. Build the smallest product that exposes a hard question about correctness, latency, safety or cost.|
|Use AI for|A bounded patch, an adversarial review and exploring independent options. Keep the initial design and release decision in human hands.|
|Defer|A reusable agent platform, graph database, custom model or unattended merging until a repeated failure justifies the extra work.|
|Test the market|Check location, level, overlap hours and fixed cash before a long interview loop. Ask for an example of a decision made by the engineer who previously owned the role.|

> **First deliverable • 9 January.** A support engineer enters a fictional payment complaint and gets a defensible next check or a request for human review. The author must defend one design trade-off and demonstrate a failure. The starter code is available. The weekly release is still open.

### How to use this review

Pages 2–3 examine the studies and engineering teams. Pages 4–6 cover jobs, money and mobility. Pages 7–9 contain the January brief and year plan. Page 10 explains grading. The HTML edition includes a searchable ledger of 613 source URLs.

[Weekly design brief](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/weekly.md)  ·  [Starter and tests](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/lab/README.md)  ·  [Original research questions](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/research-charter.md)


## 2 · When does AI actually help?

> Two controlled coding studies found effects in opposite directions. The tasks, developers and definitions of completion differed. Averaging the results would hide precisely what matters.

|Source and design|Result checked against the paper|Engineering decision|
|---|---|---|
|[Peng et al.](https://arxiv.org/pdf/2302.06590v1#page=5) Figure 6|95 randomized developers. Among HTTP-server task completers, mean time fell from 160.89 to 71.17 minutes. Estimated reduction 55.8%, 95% interval 21–89%.|Try agents on bounded, well-specified changes. Count abandoned tasks and review minutes, too.|
|[METR](https://arxiv.org/pdf/2507.09089v2#page=2) Figure 1 and [follow-up](https://metr.org/blog/2026-02-24-uplift-update/)|16 maintainers, 246 tasks in familiar repositories. Estimated time rose 19% with AI, interval 2–39%. The follow-up highlights selection bias as adoption grew.|Test changes in familiar code separately. Include time spent understanding conventions and undoing poor edits.|
|[Shen and Tamkin](https://arxiv.org/pdf/2601.20245v3#page=9) §5.2.2|52 participants analyzed. Immediate quiz gap of 4.15 out of 27, or 15.4 percentage points. Time difference inconclusive. The [company article](https://www.anthropic.com/research/AI-assistance-coding-skills) gives rounded means of 50% and 67%.|Use the November 2026 revision. After a new library task, explain the flow and change one constraint without assistance. Long-term retention remains unknown.|
|[Scaling agents](https://arxiv.org/pdf/2512.08296v3#page=13) pp. 13–14|Across 260 configurations, results depended on the task. Central coordination raised the Finance Agent score from .349 to .631. All four multi-agent variants trailed the .522 single-agent score on SWE-bench Verified.|Parallelize separable research. Compare total cost and review effort against one worker before adding coding agents.|
|[GraphRAG](https://arxiv.org/pdf/2404.16130v2#page=9) Fig. 2, Table 6|125 generated questions per corpus. Global methods won 72–83% and 72–80% of judged comprehensiveness comparisons on podcast and news material.|A win on broad summaries cannot establish accurate ticket lookup. Test lexical search and version filters first.|
|[SWE-bench](https://arxiv.org/pdf/2310.06770v3#page=6) Table 5|Across a historical benchmark of 2,294 tasks from 12 Python repositories, one BM25 setup with Claude 3 Opus applied 46.56% of patches but resolved 3.79%.|A patch that applies can still fail. Require an observable behavior check. These historical scores should not rank current models.|

> **Personal experiment.** Alternate AI-assisted and independent work on two pairs of similar tasks. Freeze acceptance examples first. Count total minutes, uncompleted attempts, unsafe errors and seven-day rework. Four tasks can inform a personal choice, with substantial uncertainty.


## 3 · What to borrow from software factories

> A software factory turns a bounded request into a proposed release through repeatable setup, execution, tests and approval. Its most valuable feature is the ability to reject a convincing but wrong result.

### Lauren Tan and Grok Bot

The [AI Engineer talk and slides](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine) show 3,127 personal production PRs in October and 10,926 team merges near 13:30. The same presentation shows a growing contributor base. These are speaker-reported counts. They do not isolate automation’s effect, the quality of merged code, hours worked or unattended merges.

Her [profile](https://github.com/poteto) identifies an xAI affiliation and the [plugin manifest](https://github.com/cursor/plugins/blob/main/pstack/.cursor-plugin/plugin.json) credits her for pstack. The [how project](https://github.com/poteto/how) explains architecture. The [overnight guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) separately describes permission boundaries, isolation and stopping conditions. Keep manual release authority in this lab.

|First-party account|Mechanism to copy|Failure to prevent|
|---|---|---|
|[Stripe Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) · Blueprints|Stripe reports over 1,300 agent-produced, human-reviewed PRs weekly. Run deterministic checks around bounded repair attempts.|Without Stripe’s infrastructure, retry loops can create more work. Cap retries and preserve the failed trace.|
|[OpenAI](https://openai.com/index/harness-engineering/) · Harness engineering|A new repository reached roughly 1,500 PRs in five months. Expose logs and make conventions easy to find.|A greenfield case has no matched control. Add a mechanical rule only for a repeat failure.|
|[Cursor](https://cursor.com/blog/scaling-agents) · Planners and workers|Shared locks stalled workers. An additional integrator became a bottleneck. Give workers isolated responsibilities.|Count review and merge conflicts across the whole change.|
|[StrongDM](https://factory.strongdm.ai/) · Scenarios|Hold acceptance scenarios outside the implementation loop. [Attractor](https://github.com/strongdm/attractor) provides specifications for building a system.|A specification is different from a tested runtime. Simulated services cannot prove production safety.|

### A small factory you can run this week

Write a one-sentence requirement and hold back a failure case. Ask a coding agent for a narrow patch. Run the withheld case in a clean checkout. Inspect the actual state and diff. Release or revert. Save one command, one result and one reason. Automate only a repeated bottleneck.


## 4 · Which teams deserve a conversation?

> Ten previously highlighted requisitions were checked individually. Seven displayed job descriptions with an application path. Three exact pages were unavailable. An application link cannot verify headcount or recruiter activity.

|Role and location|What the listing supports|How to use it|
|---|---|---|
|[Certa • SDE-2](https://jobs.ashbyhq.com/certa/7045409d-3a8f-493f-b76f-113b849db8a4) India remote|2+ backend years, Django REST, PostgreSQL, deployment and written design alternatives. US time-zone overlap.|Ask about exact hours first. Bring a one-page decision and an incident fix.|
|[Outmarket • AI](https://jobs.ashbyhq.com/outmarket/716e3319-1d72-4f8d-b5d9-efb9de1cf72f/) India or US remote|2+ ML/NLP/LLM years or 3+ software years with applied-AI interest. Python, SQL and integrated models.|Show a messy input, validated output and a failed case. Confirm local band.|
|[Amazon Now • SDE II](https://www.amazon.jobs/en/jobs/10603987/software-development-engineer-ii-amazon-now-tez) Chennai among locations|3+ non-internship development years and 2+ in architecture or design. These are external minimums.|Check internal criteria separately. Bring evidence of a design decision and rollout.|
|[Sarvam • API platform](https://jobs.ashbyhq.com/sarvam/fd9ca9f7-c546-4264-acc6-ee4e58c0e693) Bengaluru on-site|3+ years production backend, Python async, streaming, backpressure, stores and Kubernetes.|Treat as a platform benchmark if location is a constraint.|
|[Secfix • GTM backend](https://jobs.ashbyhq.com/secfix/583140f4-b26c-47b4-a9be-c7a88dc3c0f5) India remote|Early-career scope, 0–2 years, qualifying backend experience and four hours CET overlap. USD 20–32k varies by location.|Check team and leveling. Sales engineering responsibilities may differ from product infrastructure.|
|[AlgoUniversity • AI](https://www.ycombinator.com/companies/algouniversity/jobs/0qv2GAG-software-engineer-fullstack-ai-work-from-office) Bengaluru office|₹10–25L advertised. Header, overview and requirements disagree about experience. Practical coding agents and a shipped project matter.|Verify eligibility. Use for portfolio calibration.|
|[Sardine • Backend](https://jobs.ashbyhq.com/sardine/2524d206-42cb-4202-8d85-59e47c72d704/) Chennai eligible remote|7+ years. India ₹30–50L and equity. Fixed base unspecified.|Senior comparison only.|

> **Withdrawn from current comparisons.** [SigNoz](https://jobs.ashbyhq.com/signoz/d8fd6b52-8499-4dad-9903-f231e39c996d/), [Everis](https://jobs.ashbyhq.com/everis/11609271-e3db-4894-a003-2f3cbd067878) and [Interview Kickstart](https://jobs.ashbyhq.com/interview-kickstart/23e4b9c8-999a-41b2-91cf-caa63cf20888) returned “Job not found” in rendered checks. Old indexed salaries and experience thresholds are excluded. A single missing page says nothing about other roles at that company.

**Other direct readings.** [Coinbase Security Platform](https://www.coinbase.com/careers/positions/8165441) lists India remote and 3+ years. [DoorDash](https://job-boards.greenhouse.io/doordashindia/jobs/8411698) is Hyderabad hybrid, 3+ backend years. [SuperApp](https://job-boards.greenhouse.io/superapp/jobs/8829724002) in Bengaluru asks for 2–4 years. [Uber Data](https://jobs.uber.com/en/jobs/306242) lists Hyderabad or Bengaluru, 3+ years and generally at least 50% office time. Recheck before applying.


## 5 · How strong is the salary evidence?

> Published requirements are useful for deciding what to practice. Self-reported offers can suggest negotiation questions. Neither gives a probability of receiving a particular base salary.

### Interview preparation with independent support

[Amazon](https://www.amazon.jobs/content/en-gb/how-we-hire/interview-prep/software-development-topics) describes coding and system design exercises. [Microsoft](https://careers.microsoft.com/v2/global/en/hiring-tips/technical-interviewing.html/) explicitly expects testing. [Atlassian](https://www.atlassian.com/company/careers/resources/interviewing/engineering) describes systems design with changing constraints. Practice one unseen coding problem, one failure test and one design defense. Prepare a concrete ownership story from work, kept private.

The [4 November](https://leetcode.com/discuss/post/8601845/my-amazon-sde-2-interview-experience-hyd-biuf/) and [25 November](https://leetcode.com/discuss/post/8624146/) Amazon Hyderabad reports share almost identical text despite different IDs. Treat them as one account. A [PhonePe account](https://leetcode.com/discuss/post/8547106/) describes machine coding, DSA, design and a manager round. These anecdotes can supply practice prompts. They cannot establish round frequencies.

### What the original posts actually say

|Reported role|Reported base|Why simple comparison fails|
|---|---|---|
|[Amazon SDE II](https://leetcode.com/discuss/post/8499696/amazon-sde-2-compensation-blr-aug-2026-b-02ob/) Bengaluru, 3.2 years|₹43L|The post also lists current compensation of ₹21L. Confusing current and offered pay reverses the meaning.|
|[Amazon SDE II](https://leetcode.com/discuss/post/8551252/amazon-sde-2-offer-by-anonymous_user-8bte/) Bengaluru, 5 years|₹46L|Stock and joining money are separate. Years and company history differ.|
|[Amazon SDE II](https://leetcode.com/discuss/post/7670203/amazon-sde-2-by-anonymous_user-jgx9/) Bengaluru, 3.8 years|₹44L|Current fixed cash is lower. Treat this as a claim from a poster.|
|[Uber SDE II](https://leetcode.com/discuss/post/7638674/) 4.3 years|₹43.5L before PF|The poster adds ₹2.5L PF to reach ₹46L. Ask what is actually in payroll cash.|

**Evidence grade • partial.** These examples were deliberately selected to test higher-base claims. No offer letters were authenticated. Successful candidates self-select and the sample spans years and levels. The [Bengaluru all-level median](https://www.levels.fyi/t/software-engineer/locations/greater-bengaluru) of about ₹37.24L is total compensation. It cannot set an SDE II base band.

> **Ask before a long loop.** “What is the India fixed cash range at this level, excluding employer contributions, joining payments, variable pay and stock? How much overlap is expected? Which production decision would I own in my first 90 days?”


## 6 · Compare money you can keep

> Screen for eligibility first. Then compare year-one and recurring liquid savings under the same assumptions. The table shows reported all-level total compensation in local currency, never an expected offer.

|Market|Reported TC snapshot|First question before comparing|
|---|---|---|
|[Bengaluru](https://www.levels.fyi/t/software-engineer/locations/greater-bengaluru)|₹3.724M|[Tax residence](https://wmstatic-prd.incometaxindia.gov.in/web/guest/w/section-5-256) can bring foreign income into scope. Check entity, withholding, contract status and exceptions.|
|[Seattle](https://www.levels.fyi/t/software-engineer/locations/greater-seattle-area)|USD 256k|[Cap exposure](https://www.uscis.gov/working-in-the-united-states/temporary-workers/h-1b-specialty-occupations/h-1b-cap-season) varies by route. Determine sponsorship or transfer options.|
|[Toronto](https://www.levels.fyi/t/software-engineer/locations/greater-toronto-area)|CAD 153,680|[Employer-specific permits](https://www.canada.ca/en/immigration-refugees-citizenship/services/work-canada/employer-specific.html) can constrain a future move.|
|London|Withheld|[Skilled Worker](https://www.gov.uk/skilled-worker-visa/your-job) route requires an eligible job, qualifying pay and sponsor.|
|Berlin|Withheld|[Blue Card](https://www.make-it-in-germany.com/en/visa-recognition/visa-types/eu-blue-card) depends on role, qualification and applicable salary threshold.|
|[Amsterdam](https://www.levels.fyi/t/software-engineer/locations/greater-amsterdam-area)|EUR 103,151¹|[Recognised sponsor](https://ind.nl/en/residence-permits/work/highly-skilled-migrant) and income checks. Do not assume expat relief.|
|Zurich|Withheld|[Non-EU/EFTA](https://www.sem.admin.ch/en/non-eu-efta-nationals) recruitment can require labour-market evidence.|
|[Singapore](https://www.levels.fyi/t/software-engineer/locations/singapore)|SGD 116,726|[Employment Pass](https://www.mom.gov.sg/passes-and-permits/employment-pass/eligibility) requires qualifying salary and usually COMPASS.|
|[Dubai](https://www.levels.fyi/t/software-engineer/locations/dubai-are)|AED 326,897|[UAE individual taxation](https://u.ae/en/information-and-services/finance-and-investment/taxation) alone cannot resolve continuing obligations elsewhere.|

¹ The Amsterdam page returned an older 2026 snapshot, inconsistent with the earlier €116k estimate. Seattle also differed. Levels.fyi pages change and have mixed seniority. No common as-of date is asserted. Withheld means no comparable figure used here.

### A savings calculation that can change the decision

At [31 December ECB rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html), ₹99.0043 and SGD 1.3794 per euro imply ₹71.77 per SGD. An **illustrative** SGD 40k annual surplus after tax and expenses converts to ₹28.71L. Deduct SGD 8k moving costs and the first year falls to ₹22.97L. Against ₹25L in India, the first year loses about ₹2.03L. A 10% weaker SGD reduces recurring savings to ₹25.84L. Obtain actual housing, healthcare, family travel and payroll estimates.

**Equity downside.** A 0.1% stake diluted by 30% becomes 0.07%. Giving up ₹5L a year for four years needs about ₹286 crore distributable to common just to recover ₹20L, before tax, exercise and time value. Assume zero liquidity in the floor case. Get professional advice for a real cross-border decision.


## 7 · Four designs, four finished products

> One fictional payment workflow keeps each week small enough to finish. Each release must support a complete user task. Keep prior commands working.

|Saturday deadline|Design it yourself first|Product and acceptance test|
|---|---|---|
|09 Jan · Ticket router|How can the system recognize uncertainty while keeping human review manageable? Define the route, evidence and fallback contract.|Enter a complaint and receive a safe next check. Freeze ten fresh labels before querying a model. Compare the classifier with actual model replies. Report reviews, unsafe routes and elapsed time.|
|16 Jan · Runbook assistant|How are runbook versions selected? What happens when the best keyword match was revoked?|Ask a question and receive a cited next check or abstention. Test six answerable and four unsupported cases. Reject stale, invented and missing references. Compare retrieval with the whole small corpus.|
|23 Jan · Read-only investigator|Which result authorizes the next lookup? How do you distinguish two separate requests from a retry?|Investigate a synthetic order with two permitted tools. Demonstrate normal, missing, timeout, duplicate, malicious and forbidden inputs. Restart without repeating a completed lookup.|
|30 Jan · Release checker|Which bad outcome must override an improved average score? How is the prior version restored?|Compare two versions, inspect a blocked case and roll back. Freeze 20 scenarios, reserve five and repeat three times where feasible. Fail on new unsafe actions. Ask a peer to complete three tasks unaided.|

### First design exercise

A fictional team receives 120 tickets an hour and can review 30. At 25% referrals the queue has no spare capacity. A 70% referral rate would produce 84 handoffs per hour and add 54 to the backlog. The second rate comes from a tiny test mix, so this is a stress calculation. Design a clarification step. Measure wrong routes, unresolved cases and review demand together.

> **Definition of done.** Link your initial one-sentence outcome, diagram, contract, capacity estimate and rejected alternative to a clean run, normal and failure results, and one independent change. The product must work without next week’s features. Peer use and voluntary reuse are separate evidence.

[Full requirements](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/lab/README.md)  ·  [Design format](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/weekly.md)  ·  [Google SRE capacity design](https://sre.google/workbook/non-abstract-design/)  ·  [Safe retry design](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)


## 8 · The first prototype already fails usefully

> The reviewed code runs with Python 3.10 or newer and standard-library dependencies. Only synthetic data was used. No live model, real payment account or employer service was connected.

### Run from the repository root

```sh
cd 2027/lab
python3 -m unittest triage compare
python3 triage.py --eval
python3 triage.py "duplicate charge ruled out"
python3 compare.py demo.json
python3 ../research/probe.py
```

|Reproduced result|What the test establishes|What remains open|
|---|---|---|
|7 unit tests and 15/15 development cases passed|The current code meets its selected examples. Invalid reply shapes and unsupported quotes are rejected.|Whether the route is semantically justified. An exact quote can still be misleading.|
|6/10 on separate examples, 7 reviews, 1 incorrect automatic route|The baseline treats “duplicate charge ruled out” as a duplicate. This is a real failure in the toy system.|Performance on unseen complaints with realistic class frequencies.|
|Saved reply scores 9/10|The comparison program can replay JSON, count errors and expose disagreement.|The illustrative reply and key were authored together. This is **zero evidence of a model improvement**.|
|8/10 lexical, 10/10 with links, 9/10 with a stale link|Two explicit relationships resolve missing identifiers. One wrong relationship introduces a bad answer.|The value of a graph database or GraphRAG. No language model was used in this test.|
|20 vs 16 simulated calls|Conditional lookup skips four unnecessary reads. Parallel fixed reads finish in ten ticks, versus sixteen conditional ticks.|Actual latency, queueing and authorization. Parallel reads are invalid if permission depends on the first response.|

### The next experiment

Run **python3 compare.py** without a filename. Give the printed prompt to a fresh chat without the answer key. Save only its JSON array and run **python3 compare.py reply.json**. Add new examples separately, ensure the key is inaccessible to the model and settle the negation policy before looking at predictions. Time human intervention separately.

[Classifier](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/lab/triage.py)  ·  [Evaluator](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/lab/compare.py)  ·  [Simulation](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/probe.py)  ·  [Related context experiment and its limitations](https://github.com/yash-phoenix79/sophia/blob/main/evals/m2-targeted-results.md)


## 9 · A year of visible progress

> The deadlines below are decisions and experiments. They are not predictions. Protect a single active project and reuse the same work in interviews.

### The weekly rhythm

**Monday** write the outcome, flow, failure path and acceptance cases before AI feedback. **Tuesday** get one path running. **Wednesday** break the largest assumption. **Thursday** compare a fix against the baseline. **Friday** package the release. **Saturday** reproduce it, defend the design and record one decision in the existing log. Reduce scope on recovery weeks.

|Month|One outcome or decision|
|---|---|
|January|Four releases. Prepare two truthful impact stories, one mock and one team conversation. Start two well-matched approaches per normal week by midmonth.|
|February|Expose API, idempotency, load and rollback through complete weekly tasks. After ten eligible approaches without a screen, revisit targeting and evidence. Two failures at the same stage change the next practice block.|
|March|Rehearse coding, machine design, architecture and ownership. On March 31 evaluate written terms or commit to repairing the demonstrated interview gap.|
|April–May|Observe five people doing one workflow. If two report the same costly problem, test one narrow pilot. Seek a voluntary return visit. Otherwise change the problem.|
|June|On June 30 compare team learning, ownership and liquid savings. Switch only with satisfactory written terms. A better internal boundary remains a valid outcome.|
|July–September|Profile serving cost, contribute one useful upstream fix, then test willingness to pay where permitted. Deduct support and failed inference from unit economics.|
|October–December|Own a migration, let a peer operate it, rerun the January tests and compare actual outcomes with the starting point. Close the year on December 31.|

> **Last working day.** Use the morning reminder to decide whether to refresh. Bring the designs, actual releases and failures. Check five eligible roles, one comparable pay signal, one engineering report and a counterexample. Change at most one priority. No automatic research or extra tracker.

[Weekly evidence](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/README.md)  ·  [Detailed roadmap](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/plan.md)  ·  [Decision criteria](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/research-charter.md)


## 10 · What you can rely on

> Snapshot of the 2027 directory at commit 97a915f. All 19 files were read against the tree, including 13 Markdown documents, three Python programs and three JSON fixtures. The source ledger covers nine research documents.

### Source grades in the HTML edition

|Grade|URLs|Scope of the check|
|---|---|---|
|Checked|46|A specific claim, field or result was checked against the original page, indexed official text, paper or project record. This does not validate every sentence on a page.|
|Partial|11|Self-reports checked against the post, or contradictory requirements. Authenticity or interpretation remains unresolved.|
|Screen|536|Automated retrieval or subject checks only. Some job leads were found only in an index. Even substantial page text can be navigation. No claim of a complete read.|
|Unverified|16|Inadequate evidence at the original URL. Alternative sources, if used, are linked separately. No claim that the underlying fact is false.|
|Withdrawn|4|Three unavailable roles. Two URL spellings point to the same SigNoz requisition.|

### What the counts mean

**613 URL strings** were submitted for direct retrieval. Repeated exact strings were collapsed. Redirects, changed pages and alternate URLs can still refer to the same underlying material. Eight JavaScript-heavy roles received rendered checks. The HTML ledger records grade and scope by URL, with additional papers and links embedded in the report.

**165 job links** represent discovery, not hiring volume. Ten featured roles plus eight additional job descriptions were inspected for specific requirements. The earlier screen included employer names in AI title counts. It cannot measure an AI wage premium.

**201 community posts** include 101 interview IDs and 100 pay leads. A text comparison flagged a near-duplicate. A same-line pay-term and number check matched 99 entries. It cannot distinguish a past salary, employer contribution, question or offer. No offer was authenticated.

**Other catalogs** contain 33 talk titles, 75 article leads, 53 repository references and 25 research papers. Some repositories are specifications. No claim of watching every talk, deploying every tool or replicating the papers is made. The studies, hiring examples and code tests above carry the decisions.

[Job register](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/jobs.md)  ·  [Post register](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/candidate.md)  ·  [Practitioners](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/sources.md)  ·  [AI catalog](https://github.com/yash-phoenix79/career-compounding/blob/main/2027/research/ai.md)

