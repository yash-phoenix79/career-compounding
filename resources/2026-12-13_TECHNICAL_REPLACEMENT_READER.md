# Technical replacement reader — Nov 29–Dec 13

Newly authored compact study material aligned to README-linked backend, LLD, project engineering and AI interests. Dates are replacement slots, not verified historical lessons. No implementation, test execution or mastery claimed. No employer confidential data. Existing guided programme remains authoritative; no catch-up assignments.

## 2026-11-29 — HTTP

Mechanism and trade-off: Request/response semantics, headers, framing, persistent connections; HTTP/2 multiplexes streams but TCP loss can stall them.

Optional application: Implement a minimal HTTP request parser; test malformed length and partial reads.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-11-30 — TLS

Mechanism and trade-off: Authenticate peer using certificate chain and hostname; handshake establishes shared traffic keys; AEAD protects records.

Optional application: Inspect a TLS handshake with local tools; explain why encryption without authentication is insufficient.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-01 — Sessions and tokens

Mechanism and trade-off: Opaque sessions reference server state; signed tokens carry claims, not necessarily secrecy; expiry and revocation differ.

Optional application: Design logout and stolen-token handling; test expiry.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-02 — OAuth and OIDC

Mechanism and trade-off: OAuth delegates authorization; OIDC adds identity assertions. Authorization code with PKCE binds code exchange to client.

Optional application: Diagram trust boundaries; validate issuer, audience, nonce and state as appropriate.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-03 — Vending machine invariants

Mechanism and trade-off: Money uses integer minor units; inventory cannot be negative; paid-but-undispensed transactions need recovery.

Optional application: Write Java state transition table and tests for invalid transitions.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-04 — Object design

Mechanism and trade-off: Encapsulate invariants; separate policy from mechanism; prefer composition where behavior varies.

Optional application: Implement Money and Slot value objects; test invalid construction.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-05 — Idempotency

Mechanism and trade-off: Same logical request must not duplicate effects; persist key and outcome atomically with local state.

Optional application: Design duplicate request handling and provider timeout reconciliation.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-06 — Concurrency

Mechanism and trade-off: Check-then-act races violate inventory constraints; use atomic update or lock with explicit transaction boundary.

Optional application: Test two simultaneous purchases of last item.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-07 — Backpressure

Mechanism and trade-off: Bound queues and concurrency; retries amplify overload; Little's Law relates average work in system to throughput and residence time in stable conditions.

Optional application: Estimate queue growth under overload and define shedding policy.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-08 — Observability

Mechanism and trade-off: Metrics reveal aggregate symptoms; logs provide events; traces connect spans. Correlation IDs are not proof of causality.

Optional application: Define latency, errors, saturation and reconciliation alerts.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-09 — Embeddings

Mechanism and trade-off: Vectors represent learned features; cosine measures angle; similarity is not factual correctness.

Optional application: Implement cosine with zero-vector guard; test retrieval on small labeled corpus.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-10 — RAG

Mechanism and trade-off: Retrieve candidate evidence, rerank, assemble context, generate and verify. Access control must apply before disclosure.

Optional application: Create retrieval evaluation with recall@k and unsupported-answer cases.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-11 — Agents

Mechanism and trade-off: Model proposes actions; tools execute within permissions; state, budgets and verification constrain loops.

Optional application: Design a read-only agent with tool schema, timeout and failure handling.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-12 — Software factory

Mechanism and trade-off: Repeatable delivery pipeline turns requirements into tested artifacts; automation does not replace acceptance criteria.

Optional application: Define spec, tests, review gate and rollback for a small product.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

## 2026-12-13 — Synthesis

Mechanism and trade-off: Design for correctness, failure recovery, measurable outcomes and maintainability; trade-offs depend on requirements.

Optional application: Defend a payment workflow using invariants, sequence diagram, tests and SLOs.

Retrieval: explain the invariant, failure mode and alternative without notes. Evidence: unknown.

References for further study: https://www.rfc-editor.org/ ; https://openid.net/specs/openid-connect-core-1_0.html ; https://docs.oracle.com/en/java/ ; https://backend-from-first-principle.vercel.app/ . Not a freshly source-audited lesson series.
