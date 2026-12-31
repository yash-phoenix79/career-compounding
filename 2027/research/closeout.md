# 2027 research decision and refresh protocol

**[Read the 2027 evidence review and January build plan](verified-review.md)** · 1 January 2027. The new review supersedes conflicting claims below.

1 January 2027 · [Charter](research-charter.md) · [Annual plan](plan.md) · [Weekly deliverables](../weekly.md)

## Decision

Invest in applied AI and production backend ownership together. Keep independent coding, design and communication in the interview loop. The most useful portfolio evidence is the chain from a personally chosen architecture through a reproducible failure to a working fix. Start with four complete products over one synthetic incident workflow. Keep one codebase unless the user problem changes.

The earlier review mapped the market. A second pass checked source counts, earlier-career opportunities, design practice and technical counterexamples. The [updated role checks](verified-review.md) show why years, location and duties matter more than a role title. The [design review](design-evidence.md) translates research into a testable weekly habit.

## What changed and what might reverse this recommendation?

| Period or scenario | Evidence or hypothesis | Investment decision |
|---|---|---|
| 2022–23 | [Copilot experiment](https://arxiv.org/abs/2302.06590) timed a bounded coding task. Faster completion there tells us little about operating a service. | Measure total time including review, diagnosis and repair. |
| 2024 | [Anthropic](https://www.anthropic.com/research/building-effective-agents) distinguishes workflows with prescribed control flow from agents choosing their own steps. | Use a workflow for known steps. Allow autonomy only on the uncertain branch. |
| 2025–26 | [METR](https://metr.org/blog/2026-02-24-uplift-update/) discusses changing selection effects. [OpenAI](https://openai.com/index/harness-engineering/) describes agent-oriented repositories and verification. [Google Research](https://www.research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) reports task-dependent coordination effects. | Put acceptance checks outside the generator. Compare a single worker to parallel workers only on separable tasks with equal budgets. |
| 2027–30, broad autonomy | If tools reliably complete unfamiliar multi-day work at low review cost, routine integration loses value. | Shift hours to problem selection, quality criteria, architecture and distribution when three comparable changes reduce total review and rework. |
| 2027–30, constrained autonomy | If quality stalls, tool costs rise or data access tightens, predictable execution and locality matter more. | Prefer a smaller model, deterministic routing or human review where it beats the agent. Preserve systems depth in either future. |

A [short architecture decision](https://docs.cloud.google.com/architecture/architecture-decision-records) should preserve the options, constraints and reason for a choice. [AWS's retry guidance](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) makes a useful changed requirement for week three. If identical inputs can represent two different intents, define the operation identity before implementing retries.

## Two local counterexamples

From this directory run `python3 probe.py`. No external service. All scenarios are authored toys designed to isolate a mechanism. They cannot estimate real quality, inference latency or how an LLM would behave.

| Probe | Observed result | Consequence |
|---|---|---|
| Word overlap on ten synthetic questions, then two explicit relationships, then one stale relationship | 8 correct and 2 misses, then 10 correct, then 9 correct and one wrong. Correct includes appropriate abstentions. | An index can resolve identifiers and also introduce a wrong answer. Require freshness and provenance. A two-hop dictionary suffices for this demonstration. No evidence here for a graph database. |
| Ten investigations, four missing orders. Each lookup costs one simulated tick. | Serial always reads twice, 20 calls and 20 ticks. Parallel uses 20 calls and 10 ticks. Conditional execution uses 16 calls and 16 ticks. | Parallel only fits independent authorized reads with spare capacity. When the first result determines permission, choose conditional execution even if parallel looks faster. |

The lab's seven passing unit tests coexist with a classifier that incorrectly routes a negated complaint. The supplied reply is a contract fixture. A blind model comparison, user observation, commercial demand and production reliability remain unmeasured. Keep these questions open until the relevant release. No completed personal skill or shipped weekly product is inferred from these research runs.

## Coverage and limits

- [Talent and delivery](sources.md) and [AI engineering](ai.md) cover the factory accounts, 31 named talk speakers, 33 distinct talk titles, 75 article leads, 53 project references including specifications and 25 papers. The index is a discovery aid. Detailed reading is selective.
- [Roles](jobs.md) has 165 unique URLs and 65 employer or board labels. This clears the charter range's lower bound but falls short of the 205 working target. No inference of 165 open or eligible jobs.
- [Candidate material](candidate.md) has 101 interview IDs and 100 pay text matches. These are mixed-year reports, questions and possible current salaries. They cannot validate 100 offers. [Economics](economics.md) covers nine markets, with illustrative savings and equity arithmetic, not personalized tax estimates.
- [The roadmap](plan.md) covers ownership, distribution, startup downside, stop conditions and sustainability. The annual plan is a decision under uncertainty. Private work, finances and personal reviews stay out of this repository.

## Last working day • reminder only

Use the existing morning session at 06:00 India time. Use the last Monday–Friday date excluding known leave and company holidays. If the calendar is unknown, use the final weekday. The reminder invites a joint update. Do not run an automatic research cycle, open a new project or duplicate the reminder on Saturday.

**When asked to refresh**, compare the last month against this baseline within the existing budget.

1. Inspect the month's paired designs and runnable products. Identify one assumption that failed, an observed user outcome, and unfinished work. Distinguish AI output from independent understanding.
2. Check dated first-party sources on AI applications, serving, agent workflows, evaluation, graph techniques and software factories. Read one engineer's implementation and one contradictory study or failure report. Ask what got cheaper and what became harder.
3. Sample five relevant roles across India, remote-from-India, leading technology teams and startups. Confirm status, location, experience and operating responsibility. Recheck interview signals and one comparable pay data point. Separate base, total compensation, equity and cash. Verify tax, relocation, employment form and purchasing power only where relevant to a decision.
4. Return up to three credible opportunities, one keep/change/stop decision and one experiment inside the next weekly product. No change is valid. Preserve source links, dates, exclusions and uncertainty. Append only verified public-safe conclusions to the existing log and verify the commit. Keep the separate personal, quarterly and annual reviews intact.
