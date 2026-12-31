# One week, one design, one working product

Effective January 2027. The recurring deliverable is a complete user task with two linked artifacts. Reuse last week's code. A small CLI, API or interface is enough when the intended user can complete the task. Avoid a new repo, course or tracker.

## Monday • write this before asking an agent

Spend the existing 20-minute design block on a rough sketch. Keep it beside the code or link it from the existing review. The engineer writes the first version. An AI can challenge assumptions after the draft.

1. **One sentence.** “For ___, when ___ happens, my system returns ___ within ___, or safely ___.”
2. **System design.** Draw the request path through components and stores. Mark trust boundaries, state ownership and one timeout or failure path.
3. **Component design.** Specify one input/output example, a state change or schema, and an invariant. What must never happen even on a retry?
4. **Decision.** Estimate one limit with units. Choose the simplest option, name one alternative and say what evidence would reverse the choice.
5. **Acceptance.** Write a normal case and a failure case with observable expected results. Cut one feature immediately if both cases cannot run this week.

## Tuesday through Saturday

| Day | Use the same problem all week | Proof |
|---|---|---|
| Tue | Build the smallest vertical slice. Use AI for a bounded implementation, never give it private work material. | A real input reaches a useful output. |
| Wed | Break the most important assumption. | Save a failing example. Measure time, cost, quality or queue growth. |
| Thu | Fix or simplify. Compare one change to the baseline. | Explain the result and change one rule without assistance. |
| Fri | Finish and package. | Clean setup, one command or demo link, expected result, failure test and one known limitation. |
| Sat | Re-run and defend. | Explain the chosen design in two minutes. Change one constraint. Record prediction versus actual, evidence link and decision. |

**Done requires both artifacts.** The engineer must be able to explain the design, and someone following the instructions must be able to use the product from start to finish. A passing test, design-only exercise, generated patch or demo recording alone is incomplete. Count outside use and voluntary reuse separately. A failed hypothesis can be a successful release if the resulting product works and the trade-off is documented.

During on-call or recovery, shrink the task to one meaningful input and one safe failure. If incomplete, mark it honestly and finish the smallest outstanding path before expanding. No backlog of make-up projects. Use the existing [weekly evidence log](README.md). A single entry can read “Design link · release SHA and command · success/failure evidence · expected vs observed · next decision.”

## January design interviews and products

| Due | Design question to answer yourself | What another person can do | Test that could invalidate your design |
|---|---|---|---|
| Jan 9 | Can a router protect against unsafe decisions without overwhelming a review queue? | Submit a fictional complaint and obtain a route or review with evidence and a safe next check. | Try “duplicate charge ruled out” and ten fresh tickets. Compare real model output with the local classifier. |
| Jan 16 | How do document versioning and retrieval prevent stale advice? | Ask an incident question and receive an answer with a valid citation or a clear abstention. | Replace the best matching runbook with a revoked version. |
| Jan 23 | What state survives a crash between a lookup and its acknowledgement? | Investigate a synthetic order and resume after interruption with bounded read-only tools. | Replay a completed lookup, then submit a forbidden operation. |
| Jan 30 | How does a reviewer decide whether a changed assistant is safe to release? | Compare two versions, inspect a failed case, block a regression and restore the last good release. | Seed an unsafe route into an otherwise better version. The release must fail. |

[Run the lab](lab/README.md) · [Evidence and capacity challenge](research/design-evidence.md) · [Research conclusions](research/closeout.md)
