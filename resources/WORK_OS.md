# CareerOS Work OS

> Reliable engineering delivery through clear priorities, evidence-based execution, early communication, and honest review. The objective is to become an engineer people can trust with increasingly ambiguous and consequential work.

## 1. The operating contract

**North star:** deliver the right outcome predictably, with sound engineering judgment, visible ownership, and sustainable execution.

Practice these principles:

1. **Responsibility over avoidance.** Face the current state and take the next responsible action.
2. **Facts over stories.** Separate what happened from what you fear people may think.
3. **Progress over perfection.** Make the next useful slice real; improve it with evidence.
4. **Clarity over overwhelm.** Convert a large task into one observable milestone and one next action.
5. **Visibility over silence.** Surface blockers and delivery risk while there are still options.
6. **Curiosity over insecurity.** Investigate, test, and ask precise questions instead of pretending to know.
7. **Priorities over busyness.** Make capacity and trade-offs explicit.
8. **Consistency over intensity.** Keep small commitments and recover quickly after a poor day.
9. **Recovery over self-punishment.** Sustainable attention is part of engineering performance.
10. **Feedback over identity.** Own your conduct; use feedback as information, not as a verdict on your worth.

### Boundaries that keep this lean

- The team's tracker, tickets, project docs, and pull requests remain the source of truth for commitments and status.
- CareerOS is the playbook and personal learning layer, **not a second task tracker**. Link to team records; do not copy them.
- Keep one short daily work note in a notes tool you already use. Do not create a new app, dashboard, or one-file-per-day ritual.
- Record decisions only when they have lasting consequences. Record learning only when it is reusable. Put project-specific truth beside the project.
- Work delivery takes priority over optional study during work hours. Learning should reinforce real work, not become a way to avoid it.
- Do not silently accept more work than capacity allows. Negotiate scope, sequence, or timing.

## 2. Minimum viable operating loop

Use this loop every workday. The time boxes are ceilings, not extra meetings.

### Start of day — 10 minutes

1. Open the team's actual source of truth. Review commitments, deadlines, dependencies, and new requests.
2. Choose **one primary deliverable** that must move meaningfully today. Add at most two secondary items only if capacity is real.
3. Define the day's milestone as an observable output, not an activity such as "work on API."
4. Write the first physical action you can take in under ten minutes.
5. Identify the risk, dependency, or person who needs an update.

### During execution

- Start before you feel fully ready. Work on the first action for ten minutes.
- Keep a visible distinction between facts, assumptions, and unknowns.
- Work in focused blocks. At the end of a block, record the evidence gained and the next action.
- If blocked, write what you tried, what the evidence showed, and the exact help needed. Ask early enough for the answer to matter.
- If new work arrives, expose the trade-off instead of silently reshuffling every commitment.

### Midday — 5 minutes

Ask: Is the primary milestone still the right priority? What does the evidence say about progress? Has scope, timing, or risk changed? Who needs to know?

Change the plan when facts change. Do not defend a forecast that the evidence no longer supports.

### End of day — 10 minutes

1. Update the official team tracker.
2. Record what actually changed, with evidence.
3. Record any risk, owner, request, and follow-up time.
4. Send a stakeholder update if a commitment, decision, or dependency materially changed.
5. Write tomorrow's first action. Then close the workday.

## 3. Task intake and prioritisation

For each meaningful request, establish only what is needed to make a good decision:

| Field | Clarify |
|---|---|
| Outcome | What user, business, or operational result should change? |
| Done | What observable acceptance criteria, tests, review, or rollout are required? |
| Timing | What is the target date? Is it fixed, externally committed, or negotiable? |
| Ownership | Who is directly responsible and who makes the key decision? |
| Dependencies | Which people, teams, systems, approvals, or data are needed? |
| Uncertainty | What could materially change scope, quality, or timing? |
| First action | What is the next observable step? |

Do not interrogate every requester with a checklist. Clarify the missing detail only if it could change the plan or outcome.

Prioritise using:

- Customer/business impact and cost of delay.
- Fixed commitments and operational risk.
- Work that unblocks other people or critical dependencies.
- Risk reduction and reversibility.
- Effort, uncertainty, and actual available capacity.

When priorities compete, make the trade-off explicit:

> I can take this on. Given the current commitments to A and B, should I move A, move B, or reduce the scope of this request?

A realistic commitment is more valuable than an impressive list that cannot be delivered.

## 4. Milestones, estimates, and deadlines

For significant work, keep three truths visible:

- **Original commitment:** what was agreed and when.
- **Current forecast:** the best estimate based on evidence, with confidence (high, medium, or low).
- **Risk:** what could invalidate the forecast, who owns it, and when it will be checked again.

Break large work into milestones with concrete outputs. Depending on the task, useful milestones may be: requirements clarified, critical unknown investigated, design reviewed, first vertical slice implemented, validation complete, rollout/handoff complete.

Do not report progress as a percentage unless it is genuinely measurable. "80% done" hides the remaining risk. Prefer "the happy path works; retry handling and integration tests remain."

Re-estimate when new evidence changes scope, complexity, or dependencies. Do not manage a deadline by hope.

### At-risk update

Send this as soon as a commitment is plausibly at risk, not after it has already slipped:

- **Status:** completed and remaining work.
- **Risk/cause:** what changed and what evidence supports it.
- **Impact:** likely effect on scope, quality, or date.
- **Forecast:** realistic next milestone/date and confidence.
- **Plan:** mitigation or recovery action.
- **Decision needed:** priority, scope, dependency, or timeline alignment.
- **Next checkpoint:** when you will update again.

If the miss is already likely, say so plainly. Early discomfort gives the team options; a late surprise removes them.

## 5. Technical investigation and execution

Use the shared [Project Engineering Workflow](PROJECT_ENGINEERING_WORKFLOW.md) for the deeper Understand → Design → Document → Implement → Validate → Handoff method. Do not maintain a second engineering checklist here. For normal work, apply this compact loop:

1. **Frame the question.** What behavior, requirement, or decision are you trying to understand?
2. **Inspect reality.** Read the relevant code path, tests, logs, metrics, docs, and prior decisions. Reproduce the behavior when possible.
3. **Separate facts from assumptions.** Write down what is known, inferred, and still unknown.
4. **Test a hypothesis.** Run the smallest experiment that can reduce uncertainty. Record what the result proves and what it does not prove.
5. **Choose the next step.** Investigate further, implement a small slice, ask for review, or escalate a dependency.
6. **Validate and hand off.** Check acceptance criteria, relevant tests, edge/failure paths, and operational implications. State what was verified and what remains unverified.

For a consequential design, make boundaries, data/control flow, alternatives, trade-offs, and failure modes explicit; seek review before expensive implementation. For a small, reversible change, do not create a design document just to satisfy ceremony.

When stuck, answer these questions before asking for help:

- What did I expect, and what happened instead?
- What code, tests, logs, metrics, or docs did I inspect?
- What did I try, and what did it prove?
- What is the precise uncertainty?
- What is the smallest next experiment or question?

## 6. Communication and collaboration

### Manager

Treat your manager as a stakeholder and partner to align with, not an adversary or a mind-reader. Build shared expectations over time:

- Which outcomes matter most now?
- What does good execution look like at my level?
- What quality, testing, review, and documentation standards are expected?
- What update cadence is useful?
- When and how should risks be escalated?
- What would demonstrate stronger ownership at the next level?

Use 1:1 time for outcomes and impact, upcoming priorities, risks and decisions, feedback on one concrete behavior, and the next area of ownership. Share routine status asynchronously when appropriate; do not turn every 1:1 into a status recital.

### Peers and partner teams

A useful help request contains enough context to make the answer easy:

- **Problem:** the behavior or decision to resolve.
- **Expected vs actual:** what should happen and what you observed.
- **What I checked:** relevant code, logs, metrics, docs, tests, or experiments.
- **Evidence:** the result so far.
- **Specific question:** the uncertainty you need help resolving.
- **Timing/impact:** when the answer matters.

Ask before you are deeply stuck. Confirm ownership and follow-up for dependencies. Share discoveries, give credit, disagree with evidence and trade-offs, and close the loop when someone helps.

## 7. Personal records: minimum useful documentation

Team systems hold official work state. Personal notes should reduce cognitive load and preserve reusable judgment, not recreate the team's records.

### Daily work note — about 5 minutes

Keep one short entry in an existing notes tool:

- Date and link to the primary team task.
- Primary deliverable and today's milestone.
- Progress/evidence: what changed or was verified?
- Next action.
- Risk/blocker, owner, and follow-up.
- One decision, useful lesson, or behavior to improve.

Do not log every meeting or keystroke. A useful log lets you resume work without reconstructing the day.

### Decision record — only for consequential decisions

Capture context, options considered, decision and rationale, trade-offs/risks accepted, and a trigger for revisiting. Put it near the relevant project or design doc.

### Learning record — only for reusable learning

Capture the concept, your explanation in plain language, evidence from code/experiment/test/review, what remains unclear, and where it applies next. Do not copy whole tickets or documents.

For technical learning, use **Understand → Explain → Implement → Test → Review**. Reconstruct the mechanism from memory, identify trade-offs and failure cases, then prove understanding with code or an experiment. Continue using the existing backend-first-principles and LLD tracks; do not create a parallel curriculum.

## 8. Emotional regulation: act without waiting to feel ready

This is a work-practice protocol, not a diagnosis. The aim is not to eliminate discomfort before acting. The aim is to stop discomfort from silently choosing your behavior.

### Common traps and better responses

| Automatic response | Deliberate response |
|---|---|
| "I must understand everything before I start." | "I need enough clarity to run the next useful investigation." |
| "If I ask, they will think I am weak." | "A precise, evidence-backed question reduces delivery risk." |
| "I am late, so I should stay quiet until I recover." | "Early visibility gives people options." |
| "I need to finish everything today." | "I need one realistic, high-value commitment." |
| "A mistake proves I am not capable." | "A mistake is evidence about an assumption, process, or skill to improve." |
| "I need motivation first." | "I can begin with ten minutes; action can create momentum." |
| "My manager's reaction defines my worth." | "I own my conduct and can learn from feedback without outsourcing my self-respect." |
| "I should push through any level of exhaustion." | "Recovery protects sustained performance; distinguish fatigue from avoidance." |

### The 5-step reset when you notice avoidance

1. **Name it:** "I am avoiding this because it feels ambiguous / difficult / exposing."
2. **Separate fact from story:** what is observable, and what am I predicting?
3. **Choose responsibility:** what is the next action that reduces uncertainty or delivery risk?
4. **Start for ten minutes:** open the code/doc, reproduce the issue, write the question, or create the smallest test.
5. **Make reality visible:** if the work or commitment is at risk, communicate it with facts and a plan.

Use a brief calming technique or restorative break if it helps you regulate. Do not use it to postpone the first action or a necessary conversation. If anxiety or avoidance is frequent and materially impairing, professional support may be useful; a productivity system is not treatment.

## 9. Daily and weekly review

### Daily close — 3 questions

- What moved, and what evidence proves it?
- What is at risk or still unknown, and who needs to know?
- What is the first action tomorrow?

### Weekly review — 20 minutes

Review evidence, not just how the week felt:

1. What meaningful outcomes shipped or reached a milestone?
2. Where did quality, testing, or rework expose a gap?
3. Where did I resolve ambiguity or take ownership?
4. Did stakeholders hear about risks before they became surprises?
5. Which dependency or collaboration could I have handled better?
6. Which estimate or assumption was wrong, and what did I learn?
7. What repeated friction should I remove?
8. What are next week's top outcomes, and what will be explicitly parked?

Choose **one behavior** to practice the following week. Do not turn the review into a self-criticism session.

## 10. Five-day internalisation practice

The goal is behavioral evidence, not memorising slogans. Practice one deliberate action each day; repeat the cycle next week on harder situations.

| Day | Principle | Real work rep |
|---|---|---|
| 1 | Clarity over overwhelm | Take one vague deliverable and define its outcome, done criteria, milestone, and first action. |
| 2 | Curiosity over insecurity | Investigate one unknown, then ask one precise question with evidence instead of silently guessing. |
| 3 | Visibility over silence | Send an honest progress or risk update before someone has to ask. |
| 4 | Priorities over busyness | When work competes, make the scope/sequence/deadline trade-off explicit with the stakeholder. |
| 5 | Feedback over identity | Ask for feedback on one concrete behavior, extract one change, and review the week without self-attack. |

At the end of each day, record one line: **Situation → old impulse → action I chose → evidence/result → next adjustment.**

Use these if–then rules when the familiar pattern appears:

- If I feel overwhelmed, then I list current commitments and choose one next action.
- If I fear judgment, then I separate facts from predictions and start a small investigation.
- If I am blocked, then I state what I tried and ask a specific question.
- If a commitment is at risk, then I share the forecast, impact, plan, and decision needed.
- If new work arrives, then I expose the priority trade-off.
- If I am genuinely depleted, then I recover and define when I will resume.

## 11. Copy-ready templates

### Daily execution card

- **Primary outcome / team-task link:**
- **Definition of done:**
- **Today's milestone:**
- **Current forecast / confidence:**
- **First action (under 10 minutes):**
- **Risk or dependency / owner:**
- **Who needs an update:**

At close: **evidence of progress | next action | risk and follow-up | one lesson**.

### At-risk update

- Status and completed work:
- Remaining work:
- Risk/cause and evidence:
- Impact:
- Current forecast and confidence:
- Mitigation/recovery plan:
- Decision or help needed:
- Next update:

### Help request

- Problem and expected behavior:
- Actual behavior / evidence:
- What I inspected or tried:
- Specific uncertainty / question:
- Impact and when the answer is needed:

### Consequential decision

- Context:
- Options:
- Decision and rationale:
- Trade-offs / risks accepted:
- Revisit trigger:

### Weekly review

- Outcomes delivered:
- Quality / rework:
- Ownership and collaboration:
- Communication / risks surfaced:
- Wrong estimate or assumption:
- Reusable lesson:
- One behavior to practice next week:
- Next week's top outcomes / explicit trade-offs:

---

## Definition of a working Work OS

It is working when you can state the top commitment and next action quickly; stakeholders hear about risk early; blockers have owners and follow-ups; technical conclusions have evidence; notes stay brief; and a missed commitment leads to a factual recovery plan rather than avoidance.

**Operating standard:** face reality, make the next responsible move, communicate early, and leave evidence.

## 12. Professional judgment & mature ownership

Use these principles for sprint planning, task execution, collaboration and feedback. Each names its foundational root rather than reteaching the foundation.

### Ownership

- **Mature ownership** — Root: Control and accountability. Own outcomes within your role; coordinate dependencies without pretending to control them. Practice: Ask who owns each dependency and what you will personally verify.
- **Responsibility without heroism** — Root: Finite capacity. Do not routinely absorb others’ work or sacrifice recovery. Practice: Negotiate scope instead of rescuing every task.
- **Delegation** — Root: Aligned accountability and authority. Clarify outcome, scope, authority, resources, checkpoint and acceptance evidence; retain appropriate accountability. Practice: Agree the outcome, owner, checkpoint and acceptance test.
- **Authority-responsibility alignment** — Root: Control and accountability. Negotiate missing decision rights or resources. Practice: Ask for a named decision maker before accepting a deadline.
- **Proactive dependencies** — Root: Interdependence. Agree owner/date, assess alternatives, escalate early. Practice: Start external dependencies first; confirm the next checkpoint.
- **Close the loop** — Root: Feedback and verification. Verify the outcome and communicate closure. Practice: Confirm the test, handoff and stakeholder acknowledgment.

### Execution

- **Capacity before commitment** — Root: Finite capacity. Ambitious outcomes, conservative commitments. Practice: Show commitments and available capacity; negotiate a trade-off.
- **Limit work in progress** — Root: Finite attention. Finish before expanding. Practice: Keep at most two active work items; finish or explicitly park before taking more.
- **Evidence over activity** — Root: Reality and feedback. Distinguish attempted, completed and verified. Practice: Show a test result or a reviewed deliverable, not hours spent.
- **Early escalation and no surprises** — Root: Information reduces risk. Communicate risk while options remain. Practice: Share evidence, impact, forecast, mitigation and decision needed.
- **Reduce uncertainty first** — Root: Reality and feedback. Establish definition of done and test the riskiest assumption. Practice: Run one experiment or ask one precise question.
- **End-to-end thinking** — Root: Systems and consequences. Consider validation, rollout, monitoring, failure handling and customer impact. Practice: Check the unhappy path and verify operational handoff.

### Engineering judgment

- **First principles** — Root: Reality and causality. Validate assumptions using evidence. Practice: Trace the mechanism; test the hypothesis.
- **Reversible decisions** — Root: Uncertainty and optionality. Prefer reversible decisions under uncertainty; consider second-order effects. Practice: Use a small reversible experiment before a costly commitment.
- **Simplest sufficient solution** — Root: Constraints and trade-offs. Choose the simplest sufficient solution; independently verify AI output. Practice: Compare alternatives and run an independent acceptance test.
- **Intellectual humility** — Root: Fallibility and feedback. Update beliefs when evidence changes. Practice: State what changed your mind and revise the forecast.

### Emotional mastery

- **Separate emotion from responsibility** — Root: Control and accountability. Act despite discomfort. Practice: Name the fear, then send the necessary factual update.
- **Separation of tasks** — Root: Control and accountability. Own your conduct, not others’ opinions. Practice: Ask a precise question even if you fear judgment.
- **Feedback is information, not identity** — Root: Fallibility and feedback. Turn criticism into a concrete change. Practice: Clarify the observable behavior and practice the replacement.
- **Courage under uncertainty** — Root: Finite knowledge. Take the next responsible action without waiting for confidence. Practice: Start a ten-minute investigation.
- **Recovery over self-punishment** — Root: Finite capacity. Protect sustainable performance. Practice: Use recovery mode when depleted, then explicitly resume.

### People and organizational intelligence

- **Principal-agent awareness** — Root: Incentives and interdependence. Examine incentives without assuming bad faith. Practice: Ask what constraints or outcomes another team is optimizing.
- **Manage expectations** — Root: Information reduces risk. Communicate changes early. Practice: Align scope, date and decision rights before surprises occur.
- **Trust through predictability** — Root: Feedback and consistency. Clarify rather than mind-read. Practice: Keep commitments or proactively update the forecast.
- **Respectful assertiveness** — Root: Aligned accountability and authority. Optimize collective and customer outcomes while making boundaries explicit. Practice: State the trade-off respectfully and ask for a decision.

### Situation-based recall

- Blocked: evidence, precise question, owner, next checkpoint, escalation if needed.
- Overloaded: expose capacity and ask which commitment to move.
- Delegating: outcome, authority, resources, checkpoint, acceptance.
- Mistake: disclose impact, mitigate, learn, close loop.
- Ambiguity: smallest useful experiment, then update forecast.
- Feedback: clarify observable behavior and next improvement.

### REWIRE
Rotate one relevant principle in existing routine: foundational root → situation → deliberate response → observable evidence. Do not repeat entire playbook daily or add homework. Saturday review one actual professional outcome and one behavior to improve. Extend only with distinct reusable principles, not duplicate slogans. No confidential employer details. Discussed is not mastery.

## 13. Evidence-first engineering (pstack-inspired)

Owner direction 2026-12-31: adopt selected Lauren Tan / pstack practices in actual engineering work and independent practice, not a new curriculum. Start with the next normal eligible task. See [seven upstream references and evaluation dispositions](SOFTWARE_FACTORY_AND_TOOLS.md#pstack--lauren-tan--evidence-first-adoption-2026-12-31). The following is an original lightweight workflow, not an installation of upstream skills.

### Six steps for a real work item

1. **Map before modifying (HOW).** First make an independent attempt: expected behavior, entry point, call/data flow, important state/invariants, dependencies, failure modes, and questions. Use code navigation, tests and authorized documentation; an approved internal assistant can challenge the map and point to source. Label unverified assumptions. Deep-dive with one or two concrete hypotheses; timebox and ask the SME a precise question early if blocked.
2. **Specify the outcome (AIM).** Write the smallest customer-facing or engineering outcome, scope/non-goals, acceptance cases and verification command. Confirm ambiguous requirements with the owner. Do not confuse a plausible implementation with the expected behavior.
3. **Reproduce and implement (BUILD).** For bugs, obtain a safe failing regression case before the fix where feasible; explain the root cause and change the smallest necessary surface. For new features, test normal, boundary and failure cases. Personally understand and defend the diff. If blocked, report evidence, attempted approaches, next owner and next checkpoint rather than silently continuing.
4. **Prove behavior (VERIFY).** Run approved unit/integration/contract and relevant reliability checks; for a UI, a safe recording or trace may help. Backend evidence is usually assertions, service behavior and sanitized traces plus invariant/failure-case checks. Use an independent review pass where authorized; never claim passing tests that did not run.
5. **Land responsibly (REVIEW).** Review diff, data security, edge cases, failure/rollback and operational consequences. Report exact commands/results and remaining risks in the normal approved review workflow. Required approvals and CI must pass; escalate flakes, do not bypass them. Human owns the merge and any consequential actions.
6. **Compound (REFLECT).** At existing work close/weekly review, identify one useful or recurring failure. Decide whether a better regression test, lint rule, checklist or reusable insight would prevent it. Get normal team agreement before changing shared rules. Keep private internal observations in authorized work systems only, and only generalized non-confidential lessons in this personal repo/SOPHIA.

### Copy-ready prompts for an authorized internal assistant

- HOW: "Read-only investigation. Explain the relevant request/data flow, source locations, invariants and likely failure modes. Distinguish observed facts from hypotheses. Give me the smallest way to verify each; do not edit anything."
- BUG: "Challenge my root-cause hypothesis using the available code/tests. Propose a minimal reproducible failing case, the smallest fix and regression checks. Do not edit until I have reviewed the plan."
- VERIFY: "Review this change against the agreed acceptance criteria. Identify missing edge cases, data/security concerns, failure and rollback behavior. Specify reproducible checks and clearly distinguish executed evidence from suggestions."
- REFLECT: "From my verified, non-sensitive lesson, suggest one concrete prevention mechanism. Prefer a regression test or enforceable check to a long instruction. Do not modify rules or memory automatically."

### First application and completion evidence

On the next ordinary work item, allocate 10–15 minutes inside the task's existing investigation/verification time (not additional homework): map one unfamiliar flow by hand, validate the map, identify one acceptance/failure case. If it is an implementation task, continue the six-step loop as part of normal delivery. In existing FIELD OPS, ask whether the map is verified, the next action is clear and an unblock/communication is needed. At weekly review use one actual outcome: source-backed understanding, timely escalation, regression check, approved review or defect prevented. Do not report employer details here. Preserve on-call/recovery overrides and current sprint commitments.

No use of personal agents, external AI, personal GitHub, third-party skill installation, arbitrary tool execution, or data exports with employer material unless expressly authorized by employer policy. Do not automate access to login/payments, production changes, credentials, destructive tests, or unattended merging. Independent competence and reliable customer outcomes remain the goals, not number of PRs. Personal playgrounds must use synthetic data and isolated resources. No additional tracker, schedule, spend or YARA deployment.
