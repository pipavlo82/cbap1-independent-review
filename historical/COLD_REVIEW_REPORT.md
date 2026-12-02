# CBAP-1 draft-pinto-cbap-1-01 — independent cold review

**Conclusion: scoped corpus agreement established; no normative contradiction or author-vector discrepancy demonstrated in this review.** This is not certification of complete correctness, production readiness, fairness or operator independence.

The report is in two preserved stages. stage1/COLD_REVIEW_REPORT.md is the exact pre-exposure report, sealed with implementation, matrix and own vectors. This document adds differential and mutation observations without rewriting that first result.

## Authority and method

Normative source: [draft-pinto-cbap-1-01](https://datatracker.ietf.org/doc/html/draft-pinto-cbap-1-01), exact TXT SHA-256 `abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279`. No -00 inventory, schema or validator is a normative oracle for this review. The author repository was accessed only after the stage1 seal; only the -01 vector package was acquired at commit `65f3b7eea4be4727ed0c79bb88f56961b9f13b69`.

The cold verifier independently implements bounded Core Deterministic CBOR, COSE shape/header rules, strict public-data Ed25519 verification, closed payload schemas, URI component validation, role-authorized key resolution and all 22 result boundaries. The 79-row normative matrix includes implementation points, references and coverage limits. Tests compare every result field, not only a pass/fail summary.

## Results

- 95 own cases pass normally and with Python -O; the initial 82/83 run and its mistaken expectation remain preserved.
- 185/185 author results match the unchanged first verifier, normally and with -O: 182 negatives, 3 positives.
- 3 supplemental equation-valid forbidden-point bundles are rejected; depth 32 accepted and depth 33 rejected in direct decoder controls.
- 1, 500 deterministic malformed-byte probes produce no escaped exception; seed 2026120201, corpus-stream SHA-256 `35e0ace2ebb89498e13b6e8e5999cb479be8d36b9ea1440dd0140f6976141104`. Most terminate at B3; this smoke test does not exercise deep semantic coverage.
- 32 cryptography-generated signatures accepted, 32 altered-message signatures rejected, 32 S+L signatures rejected.
- 21 physical variants: 18 detected, 3 surviving backstops/conditional redundancy cases, 0 crashes. All surviving variants are named in MUTATION_REPORT.md.

## Review findings and scope boundaries

**Do not use one positive field as a verdict.** B15 may complete binding=valid before later checks fail. The full structured result, its reasons and each field's limited meaning must remain intact. CBAP-1 has no adjudication/verdict function for the underlying dispute and this implementation never emits an execution grant.

**Role resolution is not operator independence.** Key reuse across authorized roles is not rejected by the draft, and executor records may resolve to different authorized executor keys. Both are positive test cases. Neither separate keys nor distinct role entries establish independent institutions, people or clocks.

**Forum endorsement has a precise projection.** The defined forum_terms includes terms 1..10. Selection-policy/access data beyond it are issuer-authenticated through the CPO chain; valid_exact is not an endorsement of all CPO statements or fair process. This matches the specified scope, not an independently discovered defect.

**Time/nonce facts are limited.** A future execution claim relative to verifier time may yield not_open. Nonce reuse is not a rejection condition; equal or different object nonces do not establish replay resistance. The half-open interval and access horizon were tested without adding external-clock or local fairness predicates to the protocol result.

**Resource bounds have a boundary.** Byte/depth/container ceilings apply to decoded bundle objects; local trust input has no numeric protocol ceiling. The implementation does not silently truncate it. Exhaustive memory/CPU safety and denial-of-service resistance are not established.

**Internal gate coverage has limits.** Three physical mutations survive output comparisons because other predicates still constrain the same external behavior. The healthy verifier retains all gates. No100% mutation score is claimed.

## Ambiguities and assumptions

No confirmed textual contradiction emerged from this finite pass. The explicit API representation choices, selected-key structural interpretation and unordered-subpredicate attribution are listed in the frozen cold report. All are implementation boundaries, not evidence of extra protocol semantics. The corpus transport adapter is separate from CBAP's abstract-input contract. Historical section8 implementation statements are upstream reports, not fresh validation evidence.

## Evidence classification

VERIFIED locally: source and555 upstream checksum entries; stage1 preservation; own and author test agreement within recorded cases; physical mutations and supplemental signatures; reproducible commands. Archive replay is separately recorded in ARCHIVE_REPLAY.json when executed.

NOT_ESTABLISHED: exhaustive conformance, absence of all vulnerabilities/ambiguities, constant-time execution, external institutional independence, real-time clock truth, public availability, fairness, adjudication, operational authorization or production readiness. No legal judgement or trusted timestamp is implied by this local seal.

NOT_EXECUTED: deployment, network endpoint dereferencing, live authorization/execution, Guardian/VECA/ERC-8404 integration, public issue or repository change. No author implementation was run.

The independent implementation is AI-assisted and same-author reviewed. It is not an unaided human reading, separate organization audit, or cryptographic certification. Initial implementation/test/environment errors and communication typo are retained in ERRORS_AND_DISCREPANCIES.md.

## Independence limits and archive replay

The own fixture producer shares the candidate's CBOR encoder and hash helpers. Its positive round trips alone therefore cannot rule out a shared encoding/binding bug. The normative lexicographic-order probe, external cryptography signer, and later pinned author corpus supply separate checks, within their finite coverage. No stronger independence is claimed.

Fresh archive extraction verified all708 inventoried files and the19-file stage1 seal, then repeated95 own cases and185 author cases normally and with -O, plus the3 supplemental forged-point cases. All passed. The input ZIP hash and replay command exits are in ARCHIVE_REPLAY.json. The final deliverable adds that receipt and this explanation; executable and frozen stage1 bytes are unchanged.
