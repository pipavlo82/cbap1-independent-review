# Independently derived normative matrix

Authority: draft-pinto-cbap-1-01 only, plus its normative references. Coverage is finite, not a conformance certificate.

|ID|Section|Requirement (paraphrased)|Implementation|Evidence/limit|
|---|---|---|---|---|
|B01|7.1; 7.2; 7.2.1|Typed uint64 time; no text/bool coercion, before bytes|verify:uint|own-vectors.json; full 17-field expectations|
|B02|7.1; 7.2; 7.2.1|Closed abstract local inputs; ATP then sequence then entries; no key filtering|verify:local|own-vectors.json; full 17-field expectations|
|B03|7.1; 7.2; 7.2.1|Complete deterministic outer item, resource limits, re-encode equality, no tags|codec.decode|own-vectors.json; full 17-field expectations|
|B04|7.1; 7.2; 7.2.1|Closed eight-member bundle; full nonempty policy-pair shape|verify:bundle|own-vectors.json; full 17-field expectations|
|B05|7.1; 7.2; 7.2.1|At most five policy pairs; nondecreasing hashes, unique, hash integrity|verify:policy|own-vectors.json; full 17-field expectations|
|B06|7.1; 7.2; 7.2.1|CPO ordered signed pipeline; issuer role|signed:kind1|own-vectors.json; full 17-field expectations|
|B07|7.1; 7.2; 7.2.1|Acceptance ordered signed pipeline; forum role|signed:kind2|own-vectors.json; full 17-field expectations|
|B08|7.1; 7.2; 7.2.1|Authorization ordered signed pipeline; issuer role|signed:kind3|own-vectors.json; full 17-field expectations|
|B09|7.1; 7.2; 7.2.1|Verification record signed pipeline; executor role|signed:kind4|own-vectors.json; full 17-field expectations|
|B10|7.1; 7.2; 7.2.1|Execution record signed pipeline; executor role|signed:kind5|own-vectors.json; full 17-field expectations|
|B11|7.1; 7.2; 7.2.1|Authorization binds exact received CPO bytes|verify:ch|own-vectors.json; full 17-field expectations|
|B12|7.1; 7.2; 7.2.1|CPO binds exact received acceptance bytes|verify:ah|own-vectors.json; full 17-field expectations|
|B13|7.1; 7.2; 7.2.1|Action hash equals terms, authorization, verification and execution in order|verify:action|own-vectors.json; full 17-field expectations|
|B14|7.1; 7.2; 7.2.1|ABP/opaque ATP/issuer/validity/duration/URI/forum-key/policy-set predicates in order|verify:B14|own-vectors.json; full 17-field expectations|
|B15|7.1; 7.2; 7.2.1|Authorization identifier, issuer, validity project to CPO|verify:B15|own-vectors.json; full 17-field expectations|
|B16|7.1; 7.2; 7.2.1|Forum projection, signer id, exact forum authorization|verify:B16|own-vectors.json; full 17-field expectations|
|B17|7.1; 7.2; 7.2.1|Both executor records bind authorization hash|verify:B17|own-vectors.json; full 17-field expectations|
|B18|7.1; 7.2; 7.2.1|Verification binds authorization identifier and CPO hash|verify:B18|own-vectors.json; full 17-field expectations|
|B19|7.1; 7.2; 7.2.1|Execution binds verification hash and authorization identifier|verify:B19|own-vectors.json; full 17-field expectations|
|B20|7.1; 7.2; 7.2.1|Inclusive validity and verified<=executed order|verify:B20|own-vectors.json; full 17-field expectations|
|B21|7.1; 7.2; 7.2.1|Checked uint64 filing deadline addition|verify:B21|own-vectors.json; full 17-field expectations|
|B22|7.1; 7.2; 7.2.1|Forum/CPO/access horizons; half-open window, no wall-clock inference|verify:B22|own-vectors.json; full 17-field expectations|
|P01|5.2; 7.1|One complete tagged18 deterministic item, no other tags|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P02|5.2; 7.1|Array4; byte protected/payload, empty unprotected map, signature64|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P03|5.2; 7.1|Complete untagged deterministic protected map exactly alg=-19/kid bytes1..64|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P04|5.2; 7.1|Complete untagged deterministic payload item|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P05|5.2; 7.1|Closed CDDL/version/type; numeric labels; exact fixed values|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P06|5.2; 7.1|Exact protected kid equals UTF8 signer-id|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P07|5.2; 7.1|Count every role+entry-kid occurrence, exactly one; then key structure|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|P08|5.2; 7.1|Canonical A/R/S, nonidentity prime subgroups, uncofactored Ed25519 equation|signed; edwards.verify|signature, deprecated-alg, kid, trust, key-point cases; not exhaustive|
|E01|5.1; 5.4|MUST: Preferred shortest integer/length/tag arguments|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E02|5.1; 5.4|MUST: Only definite containers, <=64 members|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E03|5.1; 5.4|MUST: Unsigned/signed integers remain distinct from booleans|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E04|5.1; 5.4|MUST: Lexicographic encoded-key ordering, not length-first|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E05|5.1; 5.4|MUST: Duplicate rejection before host-map conversion|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E06|5.1; 5.4|MUST: Only false/true/null simple values; no floats|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E07|5.1; 5.4|MUST: UTF8 strict, no Unicode or URI normalization|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E08|5.1; 5.4|MUST: Outer tags forbidden; signed outer18 exactly once|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E09|5.1; 5.4|MUST: Root depth0; child depth+1; maximum32 per decoding boundary|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E10|5.1; 5.4|MUST: Byte string<=1048576 and UTF8 text<=4096|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E11|5.1; 5.4|MUST: Bundle<=8388608 before decode, after B1/B2|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E12|5.1; 5.4|MUST: Check declared length against remaining bytes before slicing/iteration|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E13|5.1; 5.4|MUST: Outer re-encoding equality is confirmation, not an independent reachable reason|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|E14|5.1; 5.4|MUST: Digest signed exact received bytes; SHA256 and domain H([domain,value])|codec; verifier.digest/H|code inspection + synthetic codec/bounds vectors; exhaustive safety not established|
|S01|5.3|terms labels1..16: id/profile/trust/issuer/validity/action/forum/policies/window/effect/access/times/nonce|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S02|5.3|CPO labels1..6; no selection statements, exact acceptance mode0|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S03|5.3|Acceptance labels1..9; digest/times/two policies/key-id|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S04|5.3|Authorization labels1..10; issuer/agent/action/validity/CPO/nonce|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S05|5.3|Verification labels1..10; action at5, CPO at6, execute=1|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S06|5.3|Execution labels1..10; authorization-id at5, action at6, executed=1|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S07|5.3|Bundle labels1..8; embedded signed bstr, opaque action bstr, nonempty policy list|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S08|5.3|Every fixed vocabulary is closed; zero duration is B14, not CDDL failure|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|S09|5.3|Nonce objects have no equality, freshness or single-use relation|schema; terms|own vectors + source mapping; no schema generated from author tooling|
|U01|5.1; 7.1 B14|Exact lowercase https and authority with nonempty host|uri|23 normative URI probes plus uppercase IPvFuture V|
|U02|5.1; 7.1 B14|No userinfo, fragment or zone identifier|uri|23 normative URI probes plus uppercase IPvFuture V|
|U03|5.1; 7.1 B14|Explicit port1..65535 lexical shortest decimal before conversion|uri|23 normative URI probes plus uppercase IPvFuture V|
|U04|5.1; 7.1 B14|Complete RFC3986 component grammar, percent triplets and ASCII|uri|23 normative URI probes plus uppercase IPvFuture V|
|U05|5.1; 7.1 B14|IP-literal validates IPv6/IPvFuture; brackets forbidden elsewhere|uri|23 normative URI probes plus uppercase IPvFuture V|
|U06|5.1; 7.1 B14|No normalization; default-port spellings remain distinct|uri|23 normative URI probes plus uppercase IPvFuture V|
|T01|5.2; 5.5; 7.1|ATP is caller-trusted exact32bytes; ABP independently derived|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|T02|5.2; 5.5; 7.1|Empty trust list is valid; unknown role without forum authorization is valid|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|T03|5.2; 5.5; 7.1|key-value contents opaque at B2; malformed matched keys count before structural test|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|T04|5.2; 5.5; 7.1|COSE key kty1/crv6/x32, optional alg=-19; kid/key_ops ignored|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|T05|5.2; 5.5; 7.1|Forum authorization absent means none; exact text, no wildcard/prefix|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|T06|5.2; 5.5; 7.1|Executor records resolve independently; no same-key or same-operator inference|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|T07|5.2; 5.5; 7.1|No protocol numeric ceiling on local trust list; operational failure must not fabricate result|verify; signed|own trust cases; resource-exhaustion operational path not exhaustively exercised|
|R01|3; 6; 7.2.1; 9|Exactly16 semantic fields plus reasons; initialized table preserved|verify; scope|full-result expectations and review|
|R02|3; 6; 7.2.1; 9|First failure only; no later derivation, no extra diagnostics in result|verify; scope|full-result expectations and review|
|R03|3; 6; 7.2.1; 9|Per-field transitions as 7.2.1, including signature-vs-shape distinction|verify; scope|full-result expectations and review|
|R04|3; 6; 7.2.1; 9|B15 binding valid can survive later rejection; not whole-protocol success|verify; scope|full-result expectations and review|
|R05|3; 6; 7.2.1; 9|B22 completes three positive fields only after all its predicates pass|verify; scope|full-result expectations and review|
|R06|3; 6; 7.2.1; 9|Reachability/retrievability always not_checked; freshness indeterminate|verify; scope|full-result expectations and review|
|R07|3; 6; 7.2.1; 9|Never infer adjudication, remedy, legal validity, operator independence or physical order|verify; scope|full-result expectations and review|
|R08|3; 6; 7.2.1; 9|Separate application clock/skew/abuse policy must not rewrite result|verify; scope|full-result expectations and review|
|D01|9.3–9.7|Consistency claim: transparency registration SHOULD and split-view detection MUST be defined|outside offline verifier|NOT_EXECUTED: no deployment/network dereferencing|
|D02|9.3–9.7|Optional dereferencing SHOULD bound redirects/time/bytes and reject privileged destinations unless authorized|outside offline verifier|NOT_EXECUTED: no deployment/network dereferencing|
|D03|9.3–9.7|Minimum-window SHOULD be local policy; syntactic validity MUST NOT imply legitimacy|outside offline verifier|NOT_EXECUTED: no deployment/network dereferencing|
|D04|9.3–9.7|Standing SHOULD use roles/policy; personal evidence SHOULD have confidentiality|outside offline verifier|NOT_EXECUTED: no deployment/network dereferencing|
|D05|9.3–9.7|Abuse/replay controls MUST NOT silently alter bound standing/window|outside offline verifier|NOT_EXECUTED: no deployment/network dereferencing|
