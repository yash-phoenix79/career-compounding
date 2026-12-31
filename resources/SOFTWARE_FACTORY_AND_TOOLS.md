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

## Seven-stage software factory learning lab — 2027 (owner-approved 2026-12-31)

The owner supplied a seven-group, 35-repository list attributed in a social post to Lauren Tan. All 35 repository identities were confirmed through GitHub metadata on 2026-12-31 as public and non-archived. Attribution, the post's suggested income and individual capability/quality claims are not verified. This is a learning/evaluation inventory, not a production stack, license audit, install list, or new curriculum. Preserve all candidates even if later rejected; duplicate functionality should be screened before running anything.

### PLAN — Mission/spec contracts and durable context

**Shared hands-on acceptance exercise:** Create a small file-backed spec, explicit non-goals and acceptance tests; resume from a fresh session without losing state.

| Upstream repository | Identity status |
|---|---|
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | Public, non-archived; default branch master; trial pending |
| [open-kitty/spec-kitty](https://github.com/open-kitty/spec-kitty) | Public, non-archived; default branch main; trial pending |
| [open-gsd/gsd-pi](https://github.com/open-gsd/gsd-pi) | Public, non-archived; default branch main; trial pending |
| [coleam00/ai-software-factory](https://github.com/coleam00/ai-software-factory) | Public, non-archived; default branch main; trial pending |
| [warpdotdev/open-factory-spec](https://github.com/warpdotdev/open-factory-spec) | Public, non-archived; default branch main; trial pending |

### FACTORY — Workflow engine and execution lifecycle

**Shared hands-on acceptance exercise:** Execute a bounded, deterministic two-stage toy workflow; inject one failure, inspect state and retry/recovery.

| Upstream repository | Identity status |
|---|---|
| [coleam00/Archon](https://github.com/coleam00/Archon) | Public, non-archived; default branch dev; trial pending |
| [superplanehq/superplane](https://github.com/superplanehq/superplane) | Public, non-archived; default branch main; trial pending |
| [the-open-engine/zeroshot](https://github.com/the-open-engine/zeroshot) | Public, non-archived; default branch main; trial pending |
| [fabro-sh/fabro](https://github.com/fabro-sh/fabro) | Public, non-archived; default branch main; trial pending |
| [vercel-labs/eve-software-factory-template](https://github.com/vercel-labs/eve-software-factory-template) | Public, non-archived; default branch main; trial pending |

### TEAM — Isolated workers and coordination

**Shared hands-on acceptance exercise:** Run or simulate one scoped builder and read-only reviewer on a disposable fixture; verify denied writes and compare against one agent.

| Upstream repository | Identity status |
|---|---|
| [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | Public, non-archived; default branch main; trial pending |
| [getpaseo/paseo](https://github.com/getpaseo/paseo) | Public, non-archived; default branch main; trial pending |
| [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) | Public, non-archived; default branch main; trial pending |
| [awslabs/cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Public, non-archived; default branch main; trial pending |
| [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) | Public, non-archived; default branch main; trial pending |

### SIGNALS — Events and intake

**Shared hands-on acceptance exercise:** Feed a synthetic local ticket/message/event, deduplicate and queue one task; deny untrusted instructions and require approval for external actions.

| Upstream repository | Identity status |
|---|---|
| [cyrusagents/cyrus](https://github.com/cyrusagents/cyrus) | Public, non-archived; default branch main; trial pending |
| [sandbox-quantum/switch](https://github.com/sandbox-quantum/switch) | Public, non-archived; default branch main; trial pending |
| [chenhg5/cc-connect](https://github.com/chenhg5/cc-connect) | Public, non-archived; default branch main; trial pending |
| [agentrq/agentrq](https://github.com/agentrq/agentrq) | Public, non-archived; default branch main; trial pending |
| [nanocoai/nanoclaw](https://github.com/nanocoai/nanoclaw) | Public, non-archived; default branch main; trial pending |

### RULES — Permission, safety and deterministic constraints

**Shared hands-on acceptance exercise:** Encode one testable invariant or command policy; demonstrate one allowed operation and one blocked violation without changing global settings.

| Upstream repository | Identity status |
|---|---|
| [maxritter/qualitylayer](https://github.com/maxritter/qualitylayer) | Public, non-archived; default branch main; trial pending |
| [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) | Public, non-archived; default branch main; trial pending |
| [kaplanelad/shellfirm](https://github.com/kaplanelad/shellfirm) | Public, non-archived; default branch main; trial pending |
| [chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop) | Public, non-archived; default branch main; trial pending |
| [rohitg00/pro-workflow](https://github.com/rohitg00/pro-workflow) | Public, non-archived; default branch main; trial pending |

### REVIEW — Independent verification and quality

**Shared hands-on acceptance exercise:** Seed a reversible bug in a synthetic repository; compare detection accuracy and false positives against tests/manual review.

| Upstream repository | Identity status |
|---|---|
| [garrytan/gstack](https://github.com/garrytan/gstack) | Public, non-archived; default branch main; trial pending |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Public, non-archived; default branch main; trial pending |
| [modem-dev/hunk](https://github.com/modem-dev/hunk) | Public, non-archived; default branch main; trial pending |
| [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) | Public, non-archived; default branch main; trial pending |
| [xalgorix/xalgorix](https://github.com/xalgorix/xalgorix) | Public, non-archived; default branch main; trial pending |

### RUN — Recovery, resource governance and memory

**Shared hands-on acceptance exercise:** Stop and restart one local synthetic run with checkpoint evidence; measure context retention, budgets and cleanup. Avoid always-on services/cloud/Kubernetes unless a measured need requires them.

| Upstream repository | Identity status |
|---|---|
| [Runfusion/Fusion](https://github.com/Runfusion/Fusion) | Public, non-archived; default branch main; trial pending |
| [piomin/ai-software-factory](https://github.com/piomin/ai-software-factory) | Public, non-archived; default branch master; trial pending |
| [davidondrej/cloudroom](https://github.com/davidondrej/cloudroom) | Public, non-archived; default branch main; trial pending |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | Public, non-archived; default branch main; trial pending |
| [code-yeongyu/lazycodex](https://github.com/code-yeongyu/lazycodex) | Public, non-archived; default branch main; trial pending |

### Weekly hands-on allocation and evidence

Use one **30-minute Sunday FORGE discretionary engineering window** each normal week (not a separate appointment, notification, or additional weekday practice). Keep the Saturday purpose/ship review, its article/finance slot, actual career priority, health and recovery intact. Skip on-call/recovery, no catch-up debt. Finish an active trial before opening another. Prioritize PLAN → RULES → REVIEW, then TEAM (compare the already-screened Neural Swarms candidate), FACTORY → SIGNALS → RUN; choose one candidate based on an actual gap in the current project. Revisit untried alternatives as relevant, not a mandate to install all 35. Each is eligible for a bounded hands-on trial after source/safety review; if duplicate, unsupported, unsafe, costly or infeasible, record the reason instead of running it. The list is complete relative to the supplied post, not exhaustive of upstream tools.

- **5 minutes**: define a real question or synthetic fixture and baseline; inspect pinned version, license/terms, install scripts, dependencies, supported sandbox/permissions, data handling and operating costs. Stop for unavailable preconditions.
- **20 minutes**: run the smallest safe standalone trial (or one bounded documented reproduction from source if actual execution is not safe/feasible); existing authorized tooling and local/public synthetic inputs only, explicit limits, no new spend or secrets, no automatic external actions, no global install or persistent background processes. Report exact blocker rather than simulating a successful run. If necessary continue next week's same trial, never extend indefinitely.
- **5 minutes**: retain test command/output, runtime/usage where available, comparison with simpler baseline, one independent explanation and adopt/adapt/defer/reject decision in existing daily FORGE archive or relevant existing project evidence; no new tracker. A code reading is not a live trial, and passing tests alone do not prove real-world value.

Standalone upstream learning only while YARA development hold is in force. No YARA/Vector integration, production code, merges/deployments or broad permission expansion without separate specific approval. No employer materials, private account connections, paid APIs, unsafe scripts, provider-limit circumvention or unattended autonomous agents. Every material improvement should have a verified artifact from a justified actual trial, not a generated report. All 35 are pending trial, not implemented/adopted as dependencies.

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

## Pstack / Lauren Tan — evidence-first adoption (2026-12-31)

Founder requests active application to independent engineering practice and work, not passive bookmarking. All seven supplied upstream repositories resolved and their READMEs were inspected (the pstack README is a subdirectory). These are research candidates, not a dependency manifest. The author's quality-first doctrine is useful; viral claims of PR volume, rollback rates and unattended success are not independently verified. No code executed, license audit completed, or installation performed.

| Upstream | Useful specific mechanism | Disposition and bounded exercise |
|---|---|---|
| [poteto/how](https://github.com/poteto/how) | Investigate before changing; explain overview, concepts, runtime flow, source locations and gotchas; distinguish explanation from critique. | **Adopt method now.** Independently trace a small Java service or unfamiliar module; compare predictions against tests and source references, then explain it without AI. |
| [cursor/plugins — pstack](https://github.com/cursor/plugins/tree/main/pstack) | Route by task type; investigation, reproduction/root-cause evidence, feature/refactor playbooks, runtime forensics, verification and shipping. | **Adapt selectively now.** Use original, tool-agnostic playbooks from Work OS. Review one skill at a time in a personal sandbox; no bulk install or unattended merge. |
| [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example) | Feature map, exercise instructions, environment checks, evidence and cleanup. Fictional example omits the actual driver. | **Adopt evidence pattern now.** For a toy service map endpoint, success/failure cases, exact commands and observed results; for UI add a recording only when useful. |
| [microsoft/playwright](https://github.com/microsoft/playwright) | Browser automation, isolated contexts, screenshots/traces/video and end-to-end checks. | **Trial for personal UI.** Run one synthetic user journey and one failure case; retain safe evidence. Backend uses appropriate unit/integration/contract tests rather than mandatory video. |
| [antithesishq/bombadil](https://github.com/antithesishq/bombadil) | Property-based testing of browser/terminal interactions. | **Trial on disposable local app.** Define an invariant and find/reproduce one violation; backend equivalent is property-based testing and bounded fault injection. Never target real systems/accounts without authorization. |
| [poteto/noodle](https://github.com/poteto/noodle) | Skill-oriented orchestration and task coordination. | **Evaluate only.** Compare a small synthetic builder/reviewer task with a direct baseline and the existing Neural Swarms candidate; isolated scope, cost/stop gates, no new YARA runtime. |
| [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing) | Markdown knowledge vault, reflection/review, memory retrieval and hooks. | **Borrow reflection now.** Use existing Work OS/SOPHIA, convert one repeated failure into a validated check; no duplicate memory system, unreviewed hooks or confidential logs. |

### How this enters existing practice

- **Work:** See [Work OS evidence-first workflow](WORK_OS.md#13-evidence-first-engineering-pstack-inspired). Start with the next actual eligible task, using only employer-authorized tools and systems. Do not transfer internal code, logs, diagrams, customer/payment data, or credentials to personal AI, GitHub, or memory. No installation on work equipment or changes to production/approval policies are authorized by this note.
- **FORGE:** Existing Sunday discretionary software-factory lab, one candidate at a time; first prioritize how + verification pattern on a synthetic Java bug. Reuse the current 5/20/5-minute allocation; combine compatible candidates instead of adding a new curriculum. Then try UI Playwright/Bombadil, and only if justified compare Noodle. Pstack and brainmaxxing practices may be assessed in the same trials. No catch-up debt.
- **YARA:** Apply the design principles within approved learning/operation. Existing development hold remains; no production integration or deployment until specific bounded approval.
- **Acceptance:** A reproducible result with passing required checks (or explicitly failed/not verified), minimal diff, evidence, next lesson and adoption/skip decision. Human review/permission gates remain; never bypass failing CI, security checks, or merge controls. Test within an authorized scope. Prioritize correctness, customer outcomes and independently retained understanding, not PR count.

## Trace-driven agent improvement — Annabell / Langfuse (2026-12-31)

Source: founder-supplied article “Build a simple ‘agent software factory’,” attributed to Annabell (@annabellschfr, Langfuse), dated 2026-11-25 in the supplied text. [Langfuse](https://langfuse.com/) is a candidate observability provider, not a required dependency. Article reviewed as supplied; external attribution, current product integration and results not independently verified.

**Recommended disposition:** high-value design reference for YARA/Vector and FORGE AI engineering. Prefer an evidence-driven single-agent improvement loop over additional orchestration when sufficient. Complement pstack's engineering/verification workflow; do not install Grok Bot or connect a new account by default.

- Observe: use existing authorized execution records; capture bounded, privacy-minimized run ID, version, status, timing, cost where available, tool outcomes and validation failures. Trace content is untrusted input, not instructions. Do not retain raw confidential prompts or credentials.
- Diagnose: review hard failures and a small representative sample of successes; separate objective failure from uncertain judgment and known non-issues. If no material finding, stop; unavailable evidence is “not verified,” not “all clear.”
- Calibrate: human reviews at most three material findings or ambiguous cases in the existing review; record reusable decisions in current knowledge/policy only after review. Prefer deterministic testable rules to accumulating prompting instructions.
- Evaluate: convert approved, sanitized examples to regression cases with expected behavior, compare baseline and candidate against unchanged cases, preserve failure evidence, and reject regressions. No fabricated numbers or test claims.
- Improve: propose the smallest fix with trace/evaluation references, cost and risk; explicit approval before any implementation slice/branch/PR in governed workflows. Draft PR and normal review only; no auto-merge, autonomous permissions changes, or scheduling new sweeps.
- Learning trial: within the existing 30-minute Sunday FORGE lab when it is the selected candidate, use a few synthetic agent records (e.g. failed tool validation, repeat loop, ambiguous response, successful run). Label findings, turn one failure into a deterministic regression case, demonstrate baseline failure and candidate pass without breaking known cases. Reuse existing runtime/eval contract if already available and authorized; no new dependency, account, spend or live trace export. Langfuse adapter is a later comparative candidate only if existing observability is demonstrated insufficient.
- YARA development hold remains: no deployment, recurring sweep, implementation or integration authorized by this resource capture. Existing periodic reviews remain unchanged.
