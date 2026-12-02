# CBAP-1 -01 cold review: first implementation freeze

Review scope: draft-pinto-cbap-1-01, an individual Internet-Draft/work in progress. AI-assisted independent Python implementation from the normative text. No author repository files, validator, schemas, inventory or vector package have been read at this freeze. Datatracker metadata links and section 8's historical implementation claims are visible in the document; they were not used as an oracle. This is not an unaided human blind reading or organizationally independent audit.

Exact acquired plain text SHA-256: abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279. The original TXT and datatracker HTML bytes and acquisition headers are retained. They are not reformatted; newly authored technical text uses LF. Source: https://datatracker.ietf.org/doc/html/draft-pinto-cbap-1-01 and https://www.ietf.org/archive/id/draft-pinto-cbap-1-01.txt.

## Findings from the text, before author vectors

1. The 22-boundary procedure and 17-entry result are implementable as a deterministic state machine. The closed transition rules matter: e.g. a later executor-record binding failure can retain binding=valid while reporting a failure reason. Treating any single positive field as authorization or total acceptance would be an application error. The implementation preserves complete expected field states.
2. Distinct cryptographic keys are neither required across roles nor evidence of independent operators. Two different executor keys are expressly admitted. Own positive fixtures cover different executor keys and the same public key authorized separately for all roles. No operator independence, adjudication, verdict on the contested action, remedy, forum competence or fairness is established.
3. The forum signs the defined projection of terms labels1..10, not labels11..16. Selection policy and access declarations outside that projection are authenticated by the issuer/CPO chain. This is a concrete scope boundary, not a discovered contradiction or a claim that the entire CPO has forum endorsement.
4. Successful verification with a future executed-at relative to verifier time is deliberately allowed and reports not_open. Equal nonces and reused evidence do not prove freshness or single use. No extra current-time validity or external clock-authority rejection was added.
5. The document's generic byte/depth/count limits do not bound the size of local trust inputs. The verifier must inspect matching occurrences without filtering malformed keys first. Large local trust sets remain a local resource concern; no truncation or partial success is implemented. MemoryError/resource failure is not converted into a fabricated protocol result.
6. URI parsing depends on full RFC3986 components, not urllib prefix checks. Exact port spellings and forum identifiers remain significant. Python ipaddress validates IPv6; an explicit component parser handles reg-name/path/query/IPvFuture. The RFC ABNF literal v is case-insensitive while https is explicitly lowercase; both v and V are accepted for IPvFuture.
7. Public-key verification is stricter than generic Ed25519 library acceptance. This implementation explicitly decodes A and R, bounds S, rejects identity/non-prime-subgroup points and applies the uncofactored equation. Independent signing uses cryptography only for synthetic fixture production; production verifier has no cryptography dependency and is not constant-time secret-key code.

## Ambiguity / implementation-choice ledger

No internally contradictory normative rule has been demonstrated in this cold pass. The following choices must be explicit rather than silently attributed to the draft:

- Local abstract values have no wire representation. This API maps byte strings to bytes, sequences to lists, local maps to dict, integers to exact Python int (bool rejected). The JSON $bytes/$map transport in own vectors is a review adapter, not CBAP wire syntax. Tuples/custom subclasses are not representations accepted by this adapter.
- Structurally admissible selected COSE_Key checks implement the predicates expressly enumerated in P07. Extra COSE_Key data does not expand authority; label2 kid and key_ops do not select/filter keys. This deserves cross-implementation probing because generic libraries may silently prefilter or enforce additional constraints.
- No unique attribution is asserted within predicates whose subconditions are unordered. Operator diagnostics are not additional protocol fields.
- CDDL schema traversal is expressed with ordered Python boolean checks; labels are checked before member values. Where multiple malformed labels coexist, only the containing closed-schema result is observable. No extra subpredicate failure taxonomy is claimed.
- Resource ceilings are byte-level checks, not a proven bound on all interpreter allocations or CPU. No zero-heap, constant-time, exhaustive parser safety, external timestamp or replay protection claim is made.
- Section8 is explicitly historical/non-normative. It is not evidence that historical -00 validator/schema behavior implements -01.

## Own tests and retained initial error

95 own complete bundle/local-input vectors pass in normal Python and -O, including one or more cases for every B1–B22 reason, complete-result checks, role/trust controls, boundary times, URI probes and malformed encoding. Twelve concurrent positive verifications agree. A deterministic-order discriminator confirms bytewise key order rather than length-first order.

The first run passed82/83. One own expected result incorrectly classified a 4097-byte Authorization agent-id at B6; the candidate returned B8 authorization_invalid with binding invalid, as required. Initial source, vectors and result are retained under initial/ and initial-test-results.json. This was an oracle/test expectation error, not a text defect. During cold self-review the IPvFuture parser's lowercase-only v was corrected before author exposure, and an uppercase-V positive test was added. The initial verifier source is retained. Neither correction is concealed as a first-try pass.

## Established / not established

Established locally: runnable independent first implementation; fixed acquired specification bytes; own positive/negative vectors; finite full-result checks; no author implementation/vector exposure before freeze.

Not established: author-vector agreement (not yet opened), complete normative conformance, independent external audit, constant-time or production suitability, resistance to all malformed inputs, institution/operator independence, physical chronology, adjudication, replay exclusion or execution authorization. No integration with Guardian, VECA or ERC-8404 and no author-repository write is performed.

Run: Python3.12 with cryptography installed for fixture generation; `python -B vectors.py`, `python -B run_tests.py`, `python -B -O run_tests.py optimized-test-results.json` in stage1. The verifier itself depends only on Python's standard library and the independently authored codec/edwards modules.
