# CBAP-1 -01 V3 independent reproduction and boundary review

**Verdict: PASS_SCOPED_CORPUS_AGREEMENT. Not full protocol/security certification. Production HOLD.**

This is post-disclosure independent research using our unchanged, previously sealed text-derived verifier. It is not a new cold read. No author validator, schema or expected-result logic replaced the verifier. Expected corpus results are read only to compare outputs after verification. No publication, push, merge, issue or message is authorized or performed.

## Exact authority and source pins

- Normative authority: draft-pinto-cbap-1-01, https://datatracker.ietf.org/doc/draft-pinto-cbap-1/01/ . Refetched exact TXT SHA-256: `abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279`, identical to the cold authority.
- Author repository clean detached HEAD: `f989acd5166b74b8866ac116d262dc5fff9bbda0`; V3 corpus tree `3726c377b010be97c1b5e06961eb797c6c45a66d`.
- V3 SHA256SUMS SHA-256: `6fff263f779cfdda078120f6c6146ec6f66401a9a4818851d43a858c7f55fbbd`.
- Prior V2 author commit: `382d63c43cfd2e66bad54bd819f333a4189cdcd0`; V2 manifest SHA-256 `025db6368d7ade4e53cbe15d41226b19786a0c06da9c4b78e678150fdc6bb79a`.
- Our preserved public historical review commit: `bd5885f9635a9e31948c19a4378fe16d3e82b8d8`. All802 archived historical payloads remain byte-identical. Historical archive, original seal, 79-row matrix,95 own vectors,185/186 results and old failures/survivors are retained.
- Frozen verifier SHA-256: `6d1c3d20110a8e54438e289dcb529922de4fabc392e7bea1fbddea46ecde207e`; codec `34278b5256eccba9f372019d5feb5041a41c5438aa12a8d1e028553c91ac9ae0`; Ed25519 `090f9fa8fc67a906e53febe2353c303cb8e9888c95723b4f1de943861fdf65a8`.

## Independently established

| Check | Result |
|---|---|
|V3 manifest payloads|660/660 hash matches|
|Historical V2 preservation|558/558 unchanged;102 new files|
|Vector identities|220 distinct IDs;200 distinct artifact/context pairs|
|Negative surface labels|95 distinct declared target surfaces, not a proof of exhaustive semantic coverage|
|Corpus classes|206 verifier-negative;14 positive|
|New vectors|34/34 match:23 negative,11 positive|
|Full structured comparison|220/220 exact17-member results, expected_reason and first-failure result match|
|Execution modes|normal,repeat,Python-O,-I,-I-O; identical full corpus matrices|
|Historical V2 result compatibility|186/186 exact previous structured results|
|New independent controls|149 normative cases match, plus13 observation-only COSE structural cases|
|Historical own vectors|95/95 replayed unchanged|
|Execution-order probes|13/13 Ed25519 mathematical/trace controls|
|Control mode replay|257/257 stable outcomes plus13/13 Ed25519 observations in each of five modes;257 includes13 observations not asserted as normative successes|

V3 is a coverage extension of the same -01 normative document, not new normative authority. The baseline byte/input-pair duplicates are explicitly retained;220 IDs do not imply220 different inputs. The adapter preserves missing/null, integer/bool, text/bytes, sequences/maps and ambiguous duplicate map representations. It does not normalize invalid local inputs before verifier admission.

## Boundary findings

**Filing and horizons:** exact four requested instants match not_open/open/open/closed. Additional one-second windows, uint64 overflow, horizon deadline−1/equal/+1 and combined earlier failures pass the text-derived expectations. See FILING_WINDOW_BOUNDARY_ANALYSIS.md. A closed filing window is not itself invalid binding or an adjudication verdict.

**Outer maps:**33 pairs fail bundle_schema_invalid;65 pairs fail outer_encoding_invalid. Independent0/8/32/33/63/64/65/66-pair malformed schemas confirm the64-pair decoding ceiling preceding closed bundle schema. Invalid local inputs precede both, duplicate keys/trailing bytes precede schema. The resource limit applies to pairs for maps; changing to32 or65 produces diagnostic output differences, not necessarily different non-reason fields. Echo's wording concern about “members” is separately attributable, not a newly discovered verifier defect.

**Ed25519:** all six ordered subconditions match combined controls. S is never reduced modulo L; A and R canonical decoding precede scalar range, then subgroup/identity gates and the uncofactored equation. Equation-valid forbidden-identity controls distinguish subgroup policy from arbitrary signature corruption. See ED25519_BOUNDARY_ANALYSIS.md. Crypto validity remains a public-data verification claim, not constant-time analysis or operator independence.

**URI:** Table1 and uppercase IPvFuture V pass their expected results. New independent URI cases exercise both affected-party-discovery and other-required positions, including combined ordering and the access_binding projection. No ERC-8404 normalization was imported. Syntactically valid :443 and no-port identifiers remain distinct. See URI_CONFORMANCE_ANALYSIS.md.

**COSE_Key:** optional alg and count-before-key-validation rules are explicit and reproduced; key_ops is explicitly ignored; COSE_Key kid cannot select entries. Additional-member structural admissibility is not fully specified by the -01 algorithm. Private d, unknown/malformed extra members, and malformed kid are observations with open structural questions, not invented mandatory rejections. Duplicate raw CBOR keys are rejected; duplicate abstract-map pair injection must not be confused with a valid unique-key map. See COSE_KEY_OPEN_QUESTIONS.md.

## Physical mutations and detection classes

27 physical variants of our verifier/codec/Ed25519 implementation were executed. Each campaign compares453 structured outputs (220 V3+138 first independent controls+95 historical own cases) and13 Ed25519 observations. The24 later filing/URI-boundary cases are replayed separately and are not counted in453. Exact candidate source hashes, observations and stdout/stderr are retained.

- 19 semantic-output detections (including direct Ed25519 acceptance booleans where stated in per-mutant observations).
- 4 diagnostic-only detections: other structured fields remain unchanged while reasons differ.
- 2 trace-only detections: removal of R prime-subgroup checking and moving S range after A subgroup.
- 2 conditional external-result-equivalent survivors: primary map-order and complete-consumption guards removed individually while deterministic re-encoding backstops remain.
- 0 unexplained survivors;0 crashed mutants. Runtime errors are not kills.

The old R-prime-only survivor's external-equivalence explanation remains valid under prime-order A and the uncofactored equation, but tracing now exposes violation of the explicitly required fifth check. This is not relabeled as a semantic kill. Historical18/21 KILLED and3 survivors remain frozen; this new27-variant campaign is distinct. Map-order/consumption equivalence is bounded to retained re-encoding guards and the supported decoder domain, not permission to delete safeguards.

This is a remaining coverage boundary: agreement on the17-member interface cannot establish internal signature-subcondition order when all such failures collapse to the same signed-object reason. The S-after-A mutant demonstrates that limitation even with the complete V3 corpus. Our Python tracing supplies separate evidence for the unchanged verifier; no new diagnostic result member is invented for CBAP-1.

## Discrepancy classification

| Observation | Classification | Action/limit |
|---|---|---|
|Initial harness counted0 negative surfaces although220 results matched|IMPLEMENTATION_DEFECT in this research aggregation only|Filtered `negative` instead of `verifier-negative`; original script/output retained; corrected95; verifier unchanged|
|Additional COSE_Key structural-member policy|SPECIFICATION_AMBIGUITY|Request clarification before prescribing rejection; no issue submitted|
|Different ignored key_ops and non-selector kid values|ALLOWED_VARIATION within the explicit ignore/non-selection rules|Does not imply all malformed additional structure is valid|
|Duplicate local key-value pair representation|NOT_ESTABLISHED as valid generic-map input; structural handling needs clarification|Do not count first-value behavior as proven normative conformance|
|Full220 V3 versus unchanged cold verifier|No discrepancy observed|Scoped comparison only|
|Cryptographic key separation as operator independence; live authorization/adjudication|NOT_ESTABLISHED|Neither claimed nor implemented|

Windows default Python lacked cryptography for the new producer; a separate Linux venv with cryptography46.0.3 was used. Corpus verification itself uses the frozen standard-library implementation. Initial path lookup mistakes and the aggregation correction are recorded in provenance/INITIAL_FAILURES.md; no failure was erased. A local seal is not independent proof of historical non-exposure or an external timestamp. Existing candidate independence classifications are not upgraded by this follow-up.

## Attribution and next steps

CryptoGeekPT authored the draft and V3 corpus. Echo independently raised the filing-window coverage and map/end-instant clarification questions (issues9/10); those findings are not claimed as ours. Pavlo/Codex performed this AI-assisted replay, own boundary controls, physical mutation classification and research packaging. The historical independent implementation remains ours; corpus expectations remain the author's comparison interface.

Remaining gaps are the COSE_Key structural contract, broader adversarial coverage beyond declared surfaces and all operational/deployment claims outside this profile. No confirmed V3 expected-result defect or frozen verifier output defect was demonstrated in the tested scope. No author validator was used as normative oracle. Keep Production HOLD; no external action is taken.
