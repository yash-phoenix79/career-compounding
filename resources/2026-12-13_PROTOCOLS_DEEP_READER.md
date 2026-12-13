# Protocols from first principles — recovery edition
Authored 2026-12-13. Replacement for Nov 29–Dec 2 technical slots, not historical delivery. Optional labs; no catch-up debt.

## Nov 29 — HTTP
### Problem and mechanism
Two independent programs need agreement on what a request means and where it ends. TCP gives ordered bytes, not application messages. A single read can return half a header or several messages. HTTP defines semantics (method, target, status, metadata) and wire representation. In HTTP/1.1 the start line and headers precede a blank line; body framing depends on message type and framing fields. Persistent connections reuse transport setup. HTTP/2 represents messages in binary frames associated with streams, allowing independent requests to interleave; a lost TCP segment can still delay delivery of subsequent bytes across streams.
### Worked case
A client sends a POST with a five-byte body "hello". The server receives headers plus "he", then "llo". A parser that assumes one read equals one request truncates the body. A correct parser buffers incrementally, tracks framing state and consumes exactly the body length before interpreting subsequent bytes. Set limits on header size, body size and time spent waiting. Never treat arbitrary bytes after a complete request as part of its body.
### Tradeoffs and failure modes
Connection reuse saves handshakes but requires correct boundaries and idle timeout policy. Streaming reduces memory but complicates cancellation and backpressure. Intermediaries that disagree about message boundaries create security risks. Reject ambiguous framing rather than inventing permissive behavior. Safe methods describe intended semantics, not guaranteed absence of server logging; idempotence concerns intended effects, not identical response bodies.
### Optional lab and assessment
Use a local Java socket pair to feed a toy parser fragments of a known-length message. Test empty body, fragmented header, premature EOF, excessive length and two sequential requests. Explicitly limit the toy implementation to a documented subset; use a maintained HTTP library in production. Explain why TCP packet boundaries are irrelevant and why retrying a POST after timeout is uncertain. Answer: bytes are a stream; the server may have committed before the response was lost.
### References and progression
RFC 9112, sections on message parsing and framing, accessed 2026-12-13: https://www.rfc-editor.org/rfc/rfc9112 (editor notes an update by RFC 9931; consult updates before production conformance). Next: authenticate and protect transport.

## Nov 30 — TLS
### Problem and mechanism
An untrusted network can observe or alter bytes. Encryption alone cannot establish who holds the other endpoint's key. TLS combines peer authentication, key establishment, transcript integrity and authenticated encryption. In a typical certificate-authenticated TLS 1.3 handshake, peers negotiate parameters and exchange ephemeral key shares; each derives shared secret material without sending the resulting traffic keys. The server presents its certificate chain and proves possession of its private key. The client checks trust and service identity. Finished messages bind the handshake to the derived secrets. Application records use symmetric authenticated encryption because it is efficient for bulk traffic.
### Terminology and worked case
A certificate binds a public key to an identity under a trust policy. A signature proves possession of a signing key over specific data; it is not encryption. AEAD combines confidentiality and integrity. Suppose a local test server presents a valid certificate for service A but the client requests service B. A trusted issuer alone is insufficient: the identity check must fail. An encrypted connection to the wrong peer is not secure authentication.
### Tradeoffs and failures
Resumption reduces latency; early data has replay considerations and must not be assumed safe for state-changing operations. TLS protects the channel, not a compromised endpoint, application authorization, or data after termination at a proxy. Never disable certificate verification to fix a deployment. Key rotation, expiry, clock errors and trust-store differences are operational concerns. Forward secrecy depends on the negotiated key establishment and key handling, not the mere presence of a certificate.
### Optional lab and assessment
Use a local TLS server and a trusted test CA; compare successful hostname verification with a deliberate mismatch. Inspect negotiated protocol and cipher suite without logging secrets. Explain why the certificate private key need not encrypt every application message, and why TLS termination changes the trust boundary. Expected: asymmetric authentication/key agreement and symmetric traffic protection have distinct jobs; downstream hops need their own protection policy.
### References and progression
RFC 8446 historical TLS 1.3 specification, accessed 2026-12-13: https://www.rfc-editor.org/rfc/rfc8446 . RFC Editor marks it obsolete in favor of RFC 9846; this lesson teaches foundational architecture, not a current conformance checklist. Next: identity across requests.

## Dec 1 — Sessions and tokens
### Problem and mechanism
A transport connection is not a durable user identity. An application must associate subsequent requests with an authenticated principal and enforce permissions each time. A server-side session maps an unpredictable identifier to state (principal, expiry, privileges). A signed token can instead carry claims verified by a recipient; a signature does not hide those claims. Both are credentials when possession grants access. Cookies are a browser transport/storage mechanism, not synonymous with sessions or JWTs.
### Worked design
A fictional shopping service issues a session identifier after login, rotates it at privilege changes and stores expiry server-side. On logout it invalidates the record. An alternative uses a five-minute access token and separately controlled refresh credential. Logout can revoke refresh capability, but a previously issued access token may remain valid until expiry unless the resource server consults revocation state. This is a deliberate consistency versus availability tradeoff, not a magic property of JWT.
### Failures and controls
Do not put sensitive data in merely encoded claims. Validate signature with an allowed algorithm and trusted key, issuer, audience and time claims; enforce application permissions separately. Cookie flags such as Secure and HttpOnly reduce particular risks but do not replace CSRF protection or XSS prevention. Avoid logging credentials. Session stores require availability and cleanup; token systems require rotation and revocation design. A stolen bearer credential can be replayed within its validity unless additional binding/control prevents it.
### Optional lab and assessment
Draw login, authenticated request, expiry, logout and stolen-credential timelines for both designs. Test expired credentials, changed privileges, wrong audience and logout behavior. Use maintained libraries rather than custom cryptography. Question: does deleting a token from the browser invalidate all copies? Answer: no; server-side validity rules determine that. Choose a design for a single web application and explain operational costs.
### References and progression
OpenID Connect Core sections 2, 3.1.3.7 and 12, accessed 2026-12-13: https://openid.net/specs/openid-connect-core-1_0.html (token-specific validation, not a complete session-management standard). Additional session security reference to verify before production: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html . Next: delegated authorization.

## Dec 2 — OAuth and OIDC
### Problem and mechanism
A third-party application may need limited access without receiving a user's password. OAuth separates client, authorization server, resource server and resource owner. The authorization code flow uses a short-lived code exchanged at the token endpoint. PKCE binds that exchange to a verifier generated by the client. OIDC adds an identity layer: the ID token conveys authentication claims to its intended client, while an access token is for resource access.
### Worked design
A fictional calendar app requests read-only access. It redirects the user to the provider, receives a code at a registered callback, validates the transaction binding and exchanges the code using its verifier. It stores tokens according to its architecture, then calls the calendar API with the access token. If it also requests OIDC authentication, it validates the ID token's issuer, audience, signature and expiry, and nonce when used. It identifies the account by issuer plus subject rather than mutable email alone.
### Tradeoffs and failures
Scopes limit requested authority but the resource server must enforce actual permissions. A valid ID token is not automatically an API access credential. Exact redirect registration, transaction binding and PKCE help prevent different classes of authorization-flow errors; they are not interchangeable magic flags. Refresh credentials require secure storage and lifecycle handling. Prefer established provider libraries and least privilege; avoid logging codes or tokens. The provider remains a dependency and its availability affects new login.
### Optional lab and assessment
Draw browser, client, provider and resource server as four trust boundaries. Mark which credential travels on each edge. Test rejected wrong issuer, wrong audience, expired token and mismatched transaction binding using a local mock provider. Question: why cannot a calendar API accept every token signed by the identity provider? Answer: token purpose, audience and authorization differ.
### References and progression
OpenID Connect Core 1.0 errata set 2, sections 2, 3.1 and 12, accessed 2026-12-13: https://openid.net/specs/openid-connect-core-1_0.html . OAuth security BCP RFC 9700 is a follow-up reference; direct retrieval failed during this recovery, so its current text was not verified here. Next: application invariants and transaction correctness.

## Evidence
All four are newly authored teaching notes. Labs and retrieval are optional; no execution or mastery observed. Preserve compact reader as provenance.