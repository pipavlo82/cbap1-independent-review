# COSE_Key Section5.2: established rules and open structural scope

Section5.5 defines local inputs as abstract values, not a wire format. This matters: a context JSON adapter is not an additional admission or normalization layer. Missing, null, integer, boolean, text, bytes, sequence and map remain distinct. The preserved adapter maintains duplicate/nonhashable map pairs instead of silently collapsing them.

| Subject | Text-backed behavior | Observed result / classification |
|---|---|---|
|alg absent|Allowed; effective required algorithm still Ed25519|Pass; no defect|
|alg present|Must be integer−19|−19 passes;−8/bool/text/null fail cpo_invalid|
|key_ops|Explicitly ignored for CBAP-1 admission and resolution|Even malformed-looking values do not change outcome; ALLOWED_VARIATION in representation, not a new mandatory rejection|
|COSE_Key kid|Not a selector; presence/value cannot change matching cardinality|Different byte strings do not select a different entry; malformed non-byte values raise a separate structural-admissibility question|
|entry-kid and role|Exact match; count all occurrences before key validation|Wrong role/kid, duplicate and valid+malformed duplicate matching entries fail; unrelated malformed entry does not interfere|
|required kty/crv/x|kty1,crv6,x32-byte bstr|Covered by frozen and V3 corpus; point decoding belongs to next signature predicate|
|private d|No explicit additional-member policy in -01|Current verifier ignores d, including wrong-type d; SPECIFICATION_AMBIGUITY about structurally admissible scope, not a fabricated MUST-reject rule|
|unknown members|No closed COSE_Key member set supplied|Current verifier ignores extras; SPECIFICATION_AMBIGUITY for the structural contract|
|malformed additional members|“structurally admissible COSE_Key” plus references, but no complete -01 additional-member algorithm|SPECIFICATION_AMBIGUITY; author clarification needed before prescribing a universal result|
|duplicate CBOR keys in signed/wire objects|Rejected by deterministic CBOR admission|Established encoding rejection, not ambiguous|
|duplicate keys injected into local key-value pair representation|Not an ordinary unique-key generic map; adapter can preserve pairs for observation|Current keyget reads first occurrence; this is NOT_ESTABLISHED as a conforming local-input domain, with SPECIFICATION_AMBIGUITY about where/how invalid local structural inputs must be rejected|

The13 observation-only additional-member cases are stored separately from125 initial normative controls. They are replayed for stable behavior, not scored as normative successes. A strict implementation could disagree on additional-key structure; such a disagreement must be resolved against the referenced COSE model and -01 wording before labeling it IMPLEMENTATION_DEFECT. This review does not substitute an invented closed-key schema for the text.

Recommended clarification questions (not submitted): enumerate the allowed/ignored COSE_Key members and type checks; state treatment of private material in public verification inputs; define how malformed additional labels/values are classified; distinguish duplicate wire encodings from invalid abstract-map input; preserve the explicit count-before-key-validation rule, kid non-selection and key_ops ignoring. No claim that distinct cryptographic keys imply independent operators is made.
