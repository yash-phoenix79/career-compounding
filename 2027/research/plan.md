# 2027 decision • build reliable AI products

**[Read the 2027 evidence review and January build plan](verified-review.md)** · 1 January 2027. The new review supersedes conflicting claims below.

**Start with [the weekly design brief](../weekly.md) and [the evidence audit](closeout.md).** Draft your own design first. Then run [the payment incident lab](../lab/README.md). Explain why the classifier misses “card billed twice”. Then compare a real model on fresh cases. The four January releases replace earlier personal project suggestions. Keep interview drills inside their existing time.

## What the research changes

The strongest near-term position is a backend engineer who can take an AI workflow from a fuzzy customer problem through failure recovery, measurement and rollout. The competing thesis is that autonomous agents will make implementation almost free. Even there, someone must select the problem, define correctness, manage access and own incidents. If models stall, those same skills transfer to non-AI infrastructure. The weakest bet is spending a quarter building coordination infrastructure before discovering whether anyone wants the result.

| Route | Primary evidence and constraint | Next move |
|---|---|---|
| 1. Internal ownership or India product/backend SDE II | [Amazon Now in Karnataka](https://www.amazon.jobs/en/jobs/10603987/software-development-engineer-ii-amazon-now-tez) lists 3+ professional years and 2+ in design or architecture. External posting, no inference about internal eligibility. | Ask a prospective lead what an engineer owned from design to on-call last quarter. Secure a scoped design decision and a before/after measurement. |
| 2. India-first AI product or platform, including global remote | [Sarvam API platform](https://jobs.ashbyhq.com/sarvam/fd9ca9f7-c546-4264-acc6-ee4e58c0e693) asks for 3+ years, streaming, backpressure, multi-tenancy and service operations. [Certa and Outmarket](verified-review.md) are remote leads. Check level and hours. | Check years and geography first. Bring a failure replay, latency distribution and cost per successful investigation. Ask for the location-specific cash band before a long loop. |
| 3. High-ownership startup, later independent product | [YC's AlgoUniversity listing](https://www.ycombinator.com/companies/algouniversity/jobs/0qv2GAG-software-engineer-fullstack-ai-work-from-office) explicitly values coding agents and shipped projects. Its experience descriptions conflict. Office work and level may conflict with the goal. | Show adoption and one product decision. Confirm mentorship, runway and fully diluted ownership. Treat relocation as an exception. |

A posting is evidence of a stated bar. It cannot establish that a team is healthy, hiring today or likely to make an offer. The [role sample](jobs.md) contains 165 distinct links. AI-related language in 110 excerpts but only 13 titles includes incidental mentions. Search duties across roles. Do not infer an AI wage premium. [Candidate reports](candidate.md) include 101 interview leads and 100 pay leads. [Glassdoor's small Flipkart sample](https://static.glassdoor.co.in/Interview/Flipkart-Interview-Questions-E300494.htm?filter.jobTitleExact=Software+Development+Engineer+%28SDE%29+II) is anecdotal too. Use [Amazon](https://www.amazon.jobs/content/en-gb/how-we-hire/interview-prep/software-development-topics) and [Atlassian](https://www.atlassian.com/company/careers/resources/interviewing/engineering) interview guides to calibrate preparation.

### How to choose a team

Ask two prospective peers separately about the last failed deployment, the last design they changed after review and who owns the first 90-day deliverable. Ask to see a public review or postmortem. Give one point per concrete example of mentorship, frequent releases, customer access, end-to-end ownership and sustainable incident response. Record unknowns separately. Treat evasive answers on equity terms, cash, work authorization or conflict rules as unresolved risks. A prestigious investor is weak evidence of learning quality.

Using the [charter](research-charter.md) weights in order, a subjective 1–5 comparison gives applied backend plus AI 5/4/5/4/5/4/5/4 = 4.55, pure agent tooling 3/5/3/4/3/4/3/3 = 3.55 and founder-first 3/4/2/3/4/5/3/2 = 3.25. These are preferences. If a real customer repeats a paid workflow or a team offers unusually strong technical mentorship, rescore. A March deadline raises the cost of speculative work.

## Five capabilities and observable tests

1. **Independent implementation.** Solve an unseen problem in 30 minutes, explain complexity, test boundaries and change one constraint without AI. Keep one familiar interview language.
2. **Systems judgment.** Draw request and failure paths. Defend idempotency, persistence, backpressure and rollback. Reproduce a duplicate or a timeout and verify the fix.
3. **AI application engineering.** Compare a baseline, structured generation and grounded retrieval on the same labelled tasks. Separate abstention from silent failure.
4. **Agent infrastructure.** Bound permissions, retries and spend. Trace a run across restart. Compare orchestration to a script at equal budget. [Factory evidence and counterarguments](ai.md).
5. **Product ownership and communication.** Observe a user, define success, ship, explain an unexpected result and show reuse. Write a one-page decision memo that a reviewer could disagree with.

Exceptional performance has no defensible universal percentile. Use external tests instead. Can a stranger reproduce the result? Does someone return voluntarily? Can a peer change the requirements and still get a working solution? Can an employer point to impact beyond the implementation?

## Execution without more hours

Keep the existing 90-minute weekday block. Use 30 minutes for unaided coding, 20 for design, 30 for the current release and 10 for tests. Across two normal days sketch one component and one system around the same failure. In a mock interview combine blocks instead of adding time. During on-call or recovery cut scope, protect sleep and resume without catch-up. During work define acceptance, owner, date and dependencies before committing. Reserve buffer. Escalate a threatened date immediately with evidence, options and next update. Keep all work data private.

| Month | Deliverable or decision |
|---|---|
| Jan | Four [AI releases](../lab/README.md). By Jan 9 prepare two impact stories and one mock. By Jan 16 test two relevant applications or referrals each normal week and one team conversation. Continue through March. |
| Feb | Weekly slices of one small service — API contract, idempotent worker, load test, rollback. Two scored mocks. If ten well-matched approaches yield no screens, review eligibility, evidence and résumé with a hiring engineer. If screens fail twice at one stage, shift that week's practice there. |
| Mar | Rehearse coding, machine coding, system design and behavioral loops. Prepare six truthful examples covering ambiguity, incident, failure, influence, trade-off and customer outcome. March 31 evaluate written offers or name the actual failed stage and choose a four-week repair. |
| Apr | Observe five people doing the same problem. Measure time and mistakes before adding features. |
| May | Run one narrow pilot if two people independently report the same expensive pain. Otherwise change the problem. |
| Jun | Compare actual roles and recurring savings. Transition by June 30 only with written terms and a stronger team. Otherwise seek a better ownership boundary internally. |
| Jul | Profile the highest-cost stage. Compare concurrency, load shedding and caching under fixed quality. |
| Aug | Offer one useful upstream reproduction or patch to a dependency actually used. Count maintainer feedback separately from submission. |
| Sep | Test repeat usage and willingness to pay. Seek one paid pilot only where employment terms allow. Report cash collected and full delivery cost separately. |
| Oct | Own one change spanning two components. Document migration, monitoring and rollback. |
| Nov | Teach a peer to operate the system and run an incident exercise without the author. |
| Dec | Re-run January cases, compare independent skill, external usage, responsibility and actual liquid savings privately. Close December 31 with one bet to continue and one to retire. |

Every week requires one personal system design paired with one usable end-to-end product. In February, expose each service change through a working user task. A contract, test, optimization or recovery demo alone is insufficient. A plan, course, or generated change without verification does not. One active build. Keep wider knowledge systems, custom frameworks and autonomous merging parked until repeated evidence demands them.

### Product and distribution test

Use [Paul Graham's manual approach](https://paulgraham.com/ds.html) and [Linear's project account](https://linear.app/now/how-we-run-projects-at-linear) as hypotheses. Start with one consenting developer using fictional tickets. Ask for the last time the problem occurred, current workaround, frequency, cost and who can approve a purchase. Observe a task before explaining the UI. Offer a short demo through an existing engineering relationship. Ask for one introduction only after a successful use. Track voluntary second use and paid conversion separately. Example economics at ₹2,000 per month less ₹300 inference, ₹200 hosting and ₹1,000 support leave ₹500 before acquisition, tax and overhead. An extra hour of support can erase the margin. Stop if nobody returns after two iterations. Never commercialize private work.

### Review and coverage

Friday review actual closure. Saturday retain command, observed result, failure and next decision in the [existing log](../README.md). On the last working day, send only a reminder. When a joint refresh is requested, sample five eligible roles, one pay signal, one new engineering report and one counterexample. Compare with the previous month, change at most one priority and keep a dated source. Quarter ends review interviewing, ownership, repeat use, money and sustainable capacity. Keep personal evidence private.

Three parallel investigations covered hiring, engineering and economics. The [practitioner index](sources.md) maps speakers and engineering accounts. The [AI report](ai.md) distinguishes selected evidence from its implementation and paper catalogs. [Nine markets](economics.md) are screens, not net-pay forecasts. These registers are discovery samples, with partial reading, mutable listings, overlapping sources and no verified census of open roles, authentic offers or talent density. No causal 2027 forecast. A real interview, written offer, blinded evaluation or paying customer outranks this analysis.
