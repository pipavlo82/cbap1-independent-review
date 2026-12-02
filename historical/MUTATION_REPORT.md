# Physical mutation campaign

Each variant is a separate physical copy of verifier.py/codec.py/edwards.py in stage2/mutants, with recorded SHA-256. The frozen healthy implementation remains unchanged. Each candidate is actually imported in an isolated subprocess and compared on95 own+3 supplemental+185 author cases (283). KILLED means a changed structured result; crashes/exceptions would be reported separately. No production permission or execution is involved.

|Mutation|Outcome|Changed results|
|---|---|---:|
|skip_signature|KILLED|18|
|ignore_role|KILLED|14|
|duplicate_trust|KILLED|7|
|ignore_atp|KILLED|3|
|skip_cpo_binding|KILLED|2|
|skip_forum_scope|KILLED|4|
|skip_forum_projection|KILLED|2|
|skip_auth_binding|KILLED|3|
|skip_time_order|KILLED|4|
|skip_overflow|KILLED|2|
|closed_deadline|KILLED|1|
|skip_access_horizon|KILLED|2|
|key_independence_invented|KILLED|2|
|remove_A_subgroup|KILLED|2|
|remove_R_subgroup|KILLED|1|
|remove_R_prime_only|SURVIVED|0|
|map_order_primary_guard|SURVIVED|0|
|remove_complete_consumption|SURVIVED|0|
|bool_as_integer|KILLED|3|
|trailing_and_reencode_removed|KILLED|18|
|ordering_and_reencode_removed|KILLED|1|

Summary:21 physical variants,18 KILLED,3 SURVIVED,0 crashes. Rejecting an admitted positive case also kills a mutant; the invented key-independence rule is tested that way. Per-mutant false-positive counts and full changed results distinguish fail-open acceptance from altered failure attribution.

Survivors, explicitly retained:

- remove_R_prime_only: R still must be nonidentity, A remains in the prime subgroup, and the uncofactored equation is still enforced. Algebraically, equality places R=[S]B-[k]A in the prime subgroup. This explains why an external-result corpus cannot isolate removal of this internally required check. The healthy verifier still performs it in order. This is not permission to omit a normative gate or a proof of complete crypto implementation safety.
- map_order_primary_guard: re-encoding equality remains, and catches noncanonical order. Removing that backstop as a second physical mutation causes a detectable change.
- remove_complete_consumption: re-encoding equality still compares against all received bytes. Removing both guards causes18 changed results. The single survivor is not mislabeled as killed.

The supplemental crafted signatures satisfy the uncofactored equation with forbidden A identity, A order2, or R identity. They are rejected by the healthy verifier and detect removal of the relevant subgroup/nonidentity guard. This is stronger evidence for those guards than arbitrary signature corruption. Independent cryptography signing cross-checks32 messages:32 valid signatures accepted;32 modified messages and32 S+L signatures rejected. This tests the verifier on public synthetic material only.
