# Final audit of CBAP-1-01 cold review

Audit date: 2026-12-02. Scope: preserved cold implementation and evidence, author corpus version identity, surviving mutations, requirement traceability and public packaging. This is a fresh audit of an existing AI-assisted review, not a second human-independent implementation.

## Status ledger

| Claim | Status | Evidence / limit |
|---|---|---|
| Original local files preserved | VERIFIED | Byte comparison of all 711 original files before/after audit; original archive digest unchanged |
| Frozen 95 own cases and 185 author cases agree | VERIFIED for these cases | Historical full result comparisons and fresh replay; not universal correctness |
| All 185 author vector identities | VERIFIED | 555 artifact/context/manifest hashes plus pinned SHA256SUMS refetched; audit/AUTHOR_VECTOR_INDEX.json |
| All 79 matrix rows traced | VERIFIED | audit/TRACEABILITY.json and .md |
| All 79 rows fully independently tested | REFUTED | 57 partial, 15 no direct cold vector, 2 scope only, 5 deployment not executed |
| Three survivors demonstrate a healthy-verifier output defect | NOT_ESTABLISHED | Conditional equivalence and backstop experiments; MUTATION_AUDIT.md |
| Historical stage-1 seal matches implementation and 95 own vectors | VERIFIED as local hash consistency | 19/19 private; 18/19 public, one disclosed omission |
| Stage 1 predates exposure by independently trusted evidence | UNVERIFIABLE from this package | Local clock/record and reported tool chronology only, no external timestamp anchor |
| Operator independence | NOT_ESTABLISHED | Distinct keys do not establish distinct independent operators |
| Deployment correctness, adjudication, production authorization | NOT_EXECUTED / outside scope | Offline verifier research only |
| Final independent-implementation-independent-vectors classification | NOT_ESTABLISHED | Candidate pending specification-author confirmation |

## Normative source and comparison

Authority: [draft-pinto-cbap-1-01](https://datatracker.ietf.org/doc/html/draft-pinto-cbap-1-01). Exact TXT SHA-256: `abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279`.

The external comparison is [vectors/cbap1-01-negative-v1 at commit 65f3b7eea4be4727ed0c79bb88f56961b9f13b69](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/tree/65f3b7eea4be4727ed0c79bb88f56961b9f13b69/vectors/cbap1-01-negative-v1). It has 182 negative and 3 positive vector IDs. IDs need not have unique artifact bytes: context-dependent cases can share the same bundle. Its SHA256SUMS digest is `3bc031133bd6c56d03ca0a15dd3dbea5575ff7b0584df78f7b590670ea8ecc36`. No -00 inventory, schema or validator was used as the normative oracle for -01.

## Coverage finding

The historical 79 rows group normative obligations; they are not an exhaustive inventory of atomic MUST clauses. The new matrix links exact own case IDs, source hashes and new audit probes, and labels author cases separately. Positive fixtures exercising a schema are not evidence that every malformed field is rejected. E04 has a separate pre-exposure key-order control, even though no direct cold vector is assigned to that row.

The 70 new probes cover CBOR boundaries, ordering, tags, byte lengths, UTF-8, depth, forbidden points, parser-entry ordering, trust-list handling and exact forum matching. They improve evidence but cannot retroactively improve the cold-stage coverage claim. Tests are finite and some use shared encoding or signing helpers; no exhaustive proof of conformance is offered.

## Historical discrepancies retained

The initial 82/83 own run includes a wrong fixture expectation for an oversized Authorization field (B6 expected; B8 correct). Initial IPvFuture handling admitted lowercase v only; a pre-exposure correction accepts v/V. Initial source, fixtures and failed results remain available. The sealed source has not been repaired after exposure to the author corpus. Historical reports are not silently rewritten; this audit narrows their coverage and provenance interpretations.

## Public release boundary

Raw HTTP response headers from one original acquisition file are not published because they include cookies. The sealed original remains privately unchanged. The public derivative explicitly lists the omission, hash and replacement. Public package hashes establish file identity, not truth of assertions or proof of non-exposure. All synthetic fixture keys are public test material, not operational credentials.
