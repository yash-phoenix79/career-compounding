# Why pair design with delivery?

**[Read the 2027 evidence review and January build plan](verified-review.md)** · 1 January 2027. The new review supersedes conflicting claims below.

Decision · 1 January 2027

Each week, design one system and ship one working product that tests its most consequential assumption. It may reuse last week's code. Someone starting from the instructions must be able to finish one useful task without waiting for next week's release.

## What the evidence supports

| Evidence | Limit | Weekly test |
|---|---|---|
| [DORA on small batches](https://dora.dev/capabilities/working-in-small-batches/) associates small changes and faster feedback with better delivery and stronger outcomes from AI adoption. | Organizational research cannot establish an ideal personal cadence. One week is the chosen deadline. | Freeze one user task. Get a complete path running early enough to observe a failure and repair it. |
| [Google SRE on concrete system design](https://sre.google/workbook/non-abstract-design/) works from constraints to rough resource needs, then revises assumptions. | The examples operate at a scale a local project may never reach. | Predict one bottleneck with units. Measure it on the prototype and name the first change needed at ten times the load. |
| [Atlassian's engineering interview guide](https://www.atlassian.com/company/careers/resources/interviewing/engineering) asks candidates to reason about reliability, cost and shifting requirements. | One employer's rubric. | Defend one rejected alternative, then have a reviewer change a constraint. Explain the revised design in two minutes. |
| [Anthropic's randomized coding study](https://www.anthropic.com/research/AI-assistance-coding-skills) reports 50% versus 67% on an immediate quiz, a 17-point gap using rounded figures. Prefer the [revised paper](https://arxiv.org/pdf/2601.20245v3#page=9) estimate of 4.15/27 or 15.4 percentage points. The speed difference was statistically inconclusive. | An unfamiliar Python library and an immediate test give limited evidence about long-term retention. | Draft the design personally before model feedback. The next day redraw it unaided and debug a seeded fault. |
| [Anthropic on agent evaluation](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes reported success from observable final state and explains why repeated trials matter. | Replaying a saved reply cannot establish model consistency. | Inspect the actual result and any effects. Repeat one uncertain live case three times where possible. Report each outcome, or label it replay-only. |

## A worked design challenge

A fictional support team receives 120 tickets per hour and can manually review 30. At that arrival rate, a sustainable review fraction is at most 25% before any buffer. A ten-case demonstration with seven referrals would imply 84 reviews per hour **if** that mix held, growing the queue by 54 per hour. This is a stress scenario, not a traffic forecast. Do not auto-route ambiguous cases just to meet capacity. Test a safer alternative such as a clarification step, then compare wrong routes, review demand and unresolved tickets side by side. Keep the underlying cases synthetic.

## Counterargument

Weekly deadlines can reward trivial demos, while elaborate design documents can become another way to avoid releasing. Use one sentence for the user outcome, a small diagram, one contract, one measurable assumption and one failure path. After the run, record what changed. If two weeks slip, drop a feature or integration and retain the design, the useful end-to-end path and its verification. Keep shipped software, independent skill and actual user adoption as separate claims.
