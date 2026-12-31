# Software Factory & Tool Notes

A working notebook for useful tools and an experiment to turn inspiration into shipped demos.

## Tools to investigate

### Context.dev
Website: https://www.context.dev/

An API for agents to search the web, scrape pages into Markdown/HTML/structured data, crawl sites, research questions with sources, run batches, and monitor page changes. It aims to package rendering, extraction, retries, and crawling infrastructure.

**Experiment:** Use it for one small workflow that needs current web information. Evaluate source quality, failure handling, latency, and credits consumed. Review data handling, limits, and current pricing before adopting it. Candidate only; not yet adopted.

### The Open Frontier
Website: https://www.theopenfrontier.com/?uc=strategy
Methodology: https://www.theopenfrontier.com/methodology
Cost calculator: https://www.theopenfrontier.com/calculator

Compares open and closed models by use case, public benchmark scores, and estimated cost. The Strategy view is one of its use-case boards: select a workload category, inspect candidate models and their benchmark breakdowns, and compare quality against estimated task cost. The site also provides broader leaderboards, intelligence-per-dollar views, and a workload cost calculator.

Its methodology says the benchmark scores come from Artificial Analysis and the cost figures use published provider rates; the site refreshes its data regularly. The rankings are useful for shortlisting, not proof that a model will perform best on our own tasks. Model versions, prices, benchmark coverage, and provider performance change.

**Experiment:** Pick one real strategy/research or coding-agent task and create a small fixed evaluation set with expected outcomes. Compare two candidate models on task success, factuality, latency, and actual cost. Use the Strategy board to shortlist, then verify against our own workload. Do not choose solely on a single composite score or estimated cost.

**Decision rule:** Choose the cheapest model that reliably clears the quality bar for the task, not the cheapest model overall. Route harder or higher-risk tasks to a stronger model only when the evaluation shows the improvement is worth the extra cost.

### Hallmark
Website: https://www.usehallmark.com/
Source: https://github.com/nutlope/hallmark

An open-source design skill for coding agents including Claude Code, Codex, and OpenCode. It guides an agent to gather real content, choose a visual direction, lay out a page, and check the result with browser-based linting.

**Experiment:** Try it on a disposable branch or small POC. Compare against a page built without the skill; review visual hierarchy, responsiveness, accessibility, content accuracy, and lint findings. Review the skill and permissions before installing it globally. Automated lint does not prove a page is accessible or good.

### Neural Swarms — priority reuse evaluation (2026-12-31)
Website: https://avbiswas.github.io/neural-swarms/
Source: https://github.com/avbiswas/neural-swarms

A real Python coding-agent harness with declarative YAML for workers, communication, write scope, token/turn budgets; message-triggered wakeups; SQLite run events and a live/replay dashboard. Repository LICENSE is MIT (2026 Avishek Biswas), pyproject reports alpha v0.1.0 and Python >=3.12; inspected README, LICENSE, pyproject and first 100 lines of config.py, sandbox.py and swarm.py on 2026-12-31. This is a partial source inspection, not a security audit or successful run. Pin an exact commit and preserve license notices if reusing code. The upstream sandbox module identifies additionally adapted Apache-2.0 material; inspect its notices before copying.

**Limitations to gate:** The default sandbox mode can warn and continue without OS isolation. Unknown command adapters are not sandboxed; network restrictions are best-effort and documented as unenforced for Codex; CLI sessions may share login directories, ACP keys are stored unencrypted in a user-only file, and the supervisor starts runs outside the caller's sandbox. Defaults without policies are permissive. Never run untrusted installer scripts/configs, auto-install global skills, access real work repos or account secrets, bypass provider limits, or assume the agent has no network. Require working isolation tests and explicit deny-by-default permissions; use a disposable public/synthetic fixture, no spend or uncontrolled spawning.

**Disposition:** Owner-approved priority harness evaluation, not production dependency. First candidate trial: existing single-agent workflow versus a two-role implementer/reviewer loop on the same small Java or TypeScript synthetic task (e.g. idempotent request handling). Review is read-only, builder confined to temporary fixture, independent deterministic tests, same model/settings where possible, bounded runtime/token/turn limits, no unattended merges, no additional spend. Test denied write, termination and log replay before trusting it. Track pass/fail, bugs found, cost/usage, elapsed time and intervention; preserve failure evidence. No trial executed here.

### Verification-first software factory — approved workflow reference (2026-12-31)
Reference: https://nolimitai.app/factory/
Related primary practitioner: [Lauren Tan (@poteto)](https://x.com/poteto)
Source screening: the page advertises a five-prompt factory; an external description identifies Decide, Enforce, Split, Land, Improve. Full prompts, exact attribution, code, licensing and performance claims not verified. The site is a third-party packaging, not established as Lauren Tan's own release. Do not execute or bulk-import its prompts, jailbreak or limit-bypass material.

**Adopt as original engineering practice, not an imported prompt pack:**
1. Decide: freeze one goal, scope, forbidden changes and deterministic acceptance criteria.
2. Enforce: executable tests, lint, permissions, budgets and stop conditions before agent work.
3. Split: independent attempts or scoped review only where the task warrants it; isolated writes, read-only verification, no mandatory agents.
4. Land: inspect diff and reproducible evidence, require human approval before merging or deploying.
5. Improve: fix the recurring failure with the smallest deterministic check or evaluated instruction; compare with the simpler baseline and reject regressions.

**Decision:** Combine this verification workflow with a bounded Neural Swarms trial only if approved, safe and demonstrably better than ordinary coding and independent tests. Use existing Vector contracts; do not build a second runtime. No code integration, live experiment, new dependency, scheduler, or paid usage performed. Existing YARA development hold requires explicit approval of the concrete implementation slice.

## How to operate: the weekend software factory

This workflow is inspired by a builder's process. Treat it as an experiment to adapt, not a law.

1. **Collect during the week.** Save ideas, products, screenshots, problems, and repositories. Add one sentence about the problem and who it helps.
2. **Rank on the weekend.** Ask an agent to score user value, urgency, differentiation, feasibility, demo potential, and estimated effort. Require reasons and evidence.
3. **Select a small batch.** Brief each idea with target user, problem, core workflow, success criterion, timebox, and non-goals.
4. **Build in parallel.** The original process uses about 5–10 agents. For the first trial, start with 2–3 isolated POCs and scale only if coordination and review are manageable. Use separate branches/worktrees and clear boundaries.
5. **Kill quickly.** Stop ideas that fail the user-value test, require too much scaffolding, or cannot produce a credible demo in the timebox. Killing ~60% is a reminder to be selective, not a quota.
6. **Iterate on winners.** Keep the best one or two, test the core flow, and fix the largest usability issues.
7. **Polish and share.** Add a README, screenshots or a short recording, setup instructions, and known limitations. Share only what is safe and ready.
8. **Repeat.** Record what worked, what failed, time and money spent, and what to change next weekend.

### Guardrails

- One weekend experiment, not ten new commitments.
- Do not sacrifice sleep, work delivery, or the current primary career project.
- POCs are disposable; promote a winner only after review.
- Define pass/fail criteria for every POC.
- Inspect agent changes and run checks; “done” is not evidence.
- Track model/API costs and time.
- Record why each killed POC was stopped.
- Require human review before deployment or public posting.

### First weekend experiment

1. Collect 8–12 ideas, each with a one-line user problem.
2. Ask an agent to rank them transparently and choose two or three.
3. Give each POC a separate branch/worktree and strict scope.
4. Build only the core workflow.
5. Score attempts on usefulness, working functionality, clarity, effort, and next-step potential.
6. Keep at most one winner for another iteration; archive or delete the rest.
7. Write a retrospective.

**Success:** two or three honest attempts, a working demo worth showing or a clear reason none qualified, and a written retrospective. Do not force a winner.

## How to evaluate any new link

For every entry, record:
- What it does.
- The concrete idea worth borrowing.
- A small experiment that can be tested in a few hours.
- Outcome: keep, adapt, or discard, with a reason.

The goal is to turn a few discoveries into shipped work, not to grow an endless bookmark list.
