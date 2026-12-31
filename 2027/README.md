# 2027 • Engineering research and delivery

Opened 31 Dec 2026. Year-end baseline below. Scope is a targeted evidence review. An empty entry means unassessed.

## What should change?

Build useful AI applications and infrastructure, grounded in systems engineering. Develop product and technical leadership through work that reaches users. Use the [existing campaign](../NEXUM_CAMPAIGN.md) and [project workflow](../resources/PROJECT_ENGINEERING_WORKFLOW.md). Keep one active personal deliverable. No separate course queue.

## Research brief

| Question | What would change a decision? |
|---|---|
| Where did engineering change from 2022–26? What could change through 2030? | Separate observed standards from forecasts. Identify durable systems skills and one practice to retire. |
| Which teams develop exceptional engineers? | Trace builders through public code, reviews, talks and postmortems. Compare big tech, infrastructure, YC, other startups and open source. Look for mentorship, autonomy, technical depth and finished products. |
| When does a software factory pay off? | Compare manual, AI-assisted and automated delivery on similar work. Count review and repair time, regressions and cost. |
| Which application and infrastructure patterns earn their complexity? | Compare deterministic workflows, one agent and multiple agents. Test context, tools, memory, graph retrieval, model serving, evaluation, security and recovery against simpler baselines. |
| Which opportunities are accessible? | Distinguish live postings, hiring criteria, interview reports and team reality. Verify remote eligibility. Compare market-level compensation evidence with assumptions and dates. Keep personal economics private. |
| What creates demand? | Identify recurring friction, workarounds, distribution and willingness to pay. Test adoption before building shared infrastructure. |
| What skills transfer? | Test unaided debugging, explanation and a changed requirement after AI-assisted work. Look for independent reuse and other people benefiting. |

Use primary artifacts and employer sources first. Include counterexamples and failed attempts. Record uncertainty and selection bias. A percentile requires a defined population and comparable measurements.

## Delivery and review

Monday choose one user, one behavior and one acceptance test. Saturday ask for the runnable change and a result. Cut scope or carry the same item forward when unfinished. Distinguish proposed, attempted, shipped, verified and reused. Reuse needs a second real use.

First candidate if still open — [vending machine](../exercises/vending-machine/README.md). Demonstrate that an out-of-stock selection preserves credit and inventory. Run a test and explain the state transition. If already verified, take the next unfinished requirement.

Last Saturday review only material changes. Outside the review, investigate a specific blocker, live opportunity or decision with a deadline. Default to continuing the current work.

## Evidence log

Append public-safe entries below or link dated notes. Exclude employer details, identifiers, personal reflections, finances and health. Never treat a planned result as an observed one.

| Date | Question or increment | Artifact or dated source | Actual result and limits | Next decision |
|---|---|---|---|---|
| 2026-12-31 | Set research scope | This brief | Planning only. No new delivery or skill result claimed. | Verify the first unfinished increment. |

For research entries include confidence, contrary evidence, decision changed or retained and a reason to revisit. For releases include test, adoption or feedback, manual intervention and any second use. No activity quotas.

## 31 December 2026 • FORGE baseline and decisions

### What can be reproduced?

- [Resource index](../tools/resource_index.py) — reran `python3 -m unittest discover -s tests -v` against the retrieved source and fixtures. Four tests passed. The [campaign](../NEXUM_CAMPAIGN.md) Java search yielded 20 occurrences, 14 keys and the recorded digest. The instructive part is the sequence of malformed input, failing case, correction and replay. This verifies the tested behavior only.
- [Vending machine](../exercises/vending-machine/README.md) — three lessons recorded. First independent artifact still marked pending at review. Start there if no newer evidence.
- [SOPHIA M2](https://github.com/yash-phoenix79/sophia/blob/main/evals/m2-targeted-results.md) — read the recorded 18 responses, no fresh model run. Core scores 23, 24 and 23 out of 24. The arm given selected records alone resolved the three context-dependent cases. This supports supplying authoritative context. General reasoning lift and automatic retrieval remain open. Small synthetic set, one batch and non-blind scoring.
- [Navigator](https://github.com/yash-phoenix79/chatgpt-navigator) — fixture tests exist. Real-interface compatibility is a distinct acceptance gate. Select a single workflow, check it on a real page with non-sensitive content and invite one tester before expanding.

### Which frontier practices merit time?

| Evidence | Decision | What could reverse it? |
|---|---|---|
| [Mitchell Hashimoto](https://mitchellh.com/writing/my-ai-adoption-journey) and [Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/) describe replaying familiar work and starting with failing tests. | Try both on one existing feature. Record human review, repair time and tests. | More intervention or regressions than the direct approach. |
| [OpenAI harness](https://openai.com/index/harness-engineering/) and [Stripe blueprints](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) describe engineering the execution environment. | Use project-local instructions, isolated changes, deterministic test commands and human release decisions. | Abstract into shared infrastructure only after a second real use. |
| [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) identifies coordination costs. [Cursor](https://cursor.com/blog/scaling-agents) explores division of labour. | Begin with one worker. Use parallel workers for separable searches or independent reviews. | Repeated trials improve verified success enough to justify extra inference and merge effort. |
| [GraphRAG](https://www.microsoft.com/en-us/research/publication/from-local-to-global-a-graph-rag-approach-to-query-focused-summarization/) targets corpus-wide synthesis. [Contextual retrieval](https://www.anthropic.com/research/contextual-retrieval) supplies a simpler comparison. | Compare keyword retrieval, scoped context and automatic retrieval on frozen cases before a graph build. | Repeated cross-document misses under a fair cost budget. |
| [METR](https://metr.org/blog/2026-02-24-uplift-update/) describes selection bias. [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills) found learning costs in a new-library task. | Keep independent transfer tests alongside delivery metrics. | Revisit delegation by task type as evidence accumulates. |

### First four normal practice weeks

1. Implement the one-slot purchase in [NEXUM](../NEXUM_CAMPAIGN.md). Check underpayment, exact payment and exhausted stock. Retain a failing and passing run.
2. Change a requirement unaided. Explain how a repeated purchase request differs from a new purchase. Test duplicate and concurrent arrivals.
3. Pick one existing user workflow. Reproduce a friction point, specify the acceptance test, give a bounded fix to an agent and review the diff. Ship or document the blocker.
4. Watch a second person use the change. Record task success, intervention and voluntary reuse separately. Decide whether to repeat, repair or stop.

### Review rhythm

Weekly evidence here. Monthly decisions on the last Saturday. In March, June, September and December compare the quarter with baseline and choose one investment to keep and one to stop. In December review the whole year, check subsequent changes on December 31 and carry forward one verified constraint. Label estimates, untested claims and gaps. Keep personal records elsewhere.

| Date | Result | Evidence | Decision |
|---|---|---|---|
| 2026-12-31 | Reproduced 4 registry tests and the recorded search digest | [Test file](../tests/test_resource_index.py) | Keep this regression pattern. Independent transfer pending. |
