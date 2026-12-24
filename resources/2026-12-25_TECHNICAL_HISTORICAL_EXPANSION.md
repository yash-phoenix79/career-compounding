# NEXUM historical technical expansion

Study edition expanded from the December 13 historical compact reader and closure manifest. New examples and retrieval questions are not evidence of what was historically delivered; original source URLs are not independently recovered here. No mastery or new homework debt. These are concise mechanism/application expansions, not original 20-minute transcripts.

## 2026-12-03 — Vending invariants

**Mechanism and limitations:** Dispense only with sufficient balance and stock; successful purchase updates state consistently. Hardware failure is not equivalent to successful transition.

**Worked application / retrieval:** Test insufficient funds, empty stock, cancellation, duplicate confirmation and dispense failure.

**Key takeaway:** Dispense only with sufficient balance and stock; successful purchase updates state consistently.

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-04 — Object design

**Mechanism and limitations:** Objects own coherent behavior and invariants, not arbitrary data bags; composition isolates changing policies.

**Worked application / retrieval:** Model inventory, selection, payment and outcome; test invalid transitions through public API.

**Key takeaway:** Objects own coherent behavior and invariants, not arbitrary data bags; composition isolates changing policies..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-05 — Idempotency

**Mechanism and limitations:** Stable operation identity connects retries to one intent; persist identity and outcome atomically or reconcile durable effect.

**Worked application / retrieval:** Race same-key requests, assert one effect; reject conflicting payload.

**Key takeaway:** Stable operation identity connects retries to one intent; persist identity and outcome atomically or reconcile durable effect..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-06 — Concurrency

**Mechanism and limitations:** Shared state creates interleavings; locking, ownership or atomic operations protect invariants. Visibility and mutual exclusion differ.

**Worked application / retrieval:** Two threads compete for last item; assert one success and avoid deadlock.

**Key takeaway:** Shared state creates interleavings; locking, ownership or atomic operations protect invariants.

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-07 — Backpressure

**Mechanism and limitations:** When arrival exceeds service rate queues grow; capacity limits and shedding preserve availability.

**Worked application / retrieval:** 100 incoming/s and 80 service/s grow backlog by 20/s; simulate bounded queue and recovery.

**Key takeaway:** When arrival exceeds service rate queues grow; capacity limits and shedding preserve availability..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-08 — Observability

**Mechanism and limitations:** Metrics summarize behavior, logs contextualize events, traces connect request paths; avoid sensitive details.

**Worked application / retrieval:** Instrument latency, failures and saturation; reproduce and locate a synthetic timeout.

**Key takeaway:** Metrics summarize behavior, logs contextualize events, traces connect request paths; avoid sensitive details..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-09 — Embeddings

**Mechanism and limitations:** Representations permit geometric similarity, which is model-dependent and not guaranteed relevance.

**Worked application / retrieval:** Compute cosine for simple vectors and compare to lexical matching of exact identifiers.

**Key takeaway:** Representations permit geometric similarity, which is model-dependent and not guaranteed relevance..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-10 — RAG

**Mechanism and limitations:** Retrieval quality, ranking and context constraints shape generation; context is untrusted and citations need validation.

**Worked application / retrieval:** Build answerable/unanswerable fixture, measure retrieval, verify references and abstention.

**Key takeaway:** Retrieval quality, ranking and context constraints shape generation; context is untrusted and citations need validation..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-11 — Agents

**Mechanism and limitations:** Tool-calling loops need deterministic permissions, validation, bounded budgets and stopping conditions.

**Worked application / retrieval:** Inject invalid arguments, malicious tool content and timeout; verify denial and termination.

**Key takeaway:** Tool-calling loops need deterministic permissions, validation, bounded budgets and stopping conditions..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-12 — Software factory

**Mechanism and limitations:** Repeatable transformations with acceptance evidence, provenance and independent review reduce risk; orchestration alone is not correctness.

**Worked application / retrieval:** Define one change, tests, review and rollback; reproduce build before expanding.

**Key takeaway:** Repeatable transformations with acceptance evidence, provenance and independent review reduce risk; orchestration alone is not correctness..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.

## 2026-12-13 — Synthesis

**Mechanism and limitations:** Contracts, state, concurrency, retries, capacity and observability interlock; choose trade-offs from constraints.

**Worked application / retrieval:** Implement small synthetic reservation, test races, retry and failure; defend limitations.

**Key takeaway:** Contracts, state, concurrency, retries, capacity and observability interlock; choose trade-offs from constraints..

**Evidence:** historical delivery remains as labeled in the original manifest; independent application unverified.
