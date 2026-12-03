# CBAP-1 author review closure

3 December 2026. Post-disclosure follow-up to the independent review of `draft-pinto-cbap-1-01`.

## Author disposition

CryptoGeekPT agreed with all 79 grouped normative statements in the frozen matrix and asked for the textual basis of E03. The author confirmed that the 182 negative v1 IDs were correctly assigned to the review's B rows from the published `target_surface` values. The three positive v1 controls are excluded from that assignment. The complete result comparison uses all 17 members: 16 semantic fields and the reason list. The corpus target identifies what a case exercises. It is metadata outside the verifier result. [Issue #1](https://github.com/pipavlo82/cbap1-independent-review/issues/1) · [Detailed matrix review](https://github.com/pipavlo82/cbap1-independent-review/issues/1#issuecomment-7391868413).

The author agreed with the **conditional external-result equivalence** of the three surviving mutants:

- `remove_R_prime_only` depends on retaining canonical decoding of R, rejecting its identity, retaining A's prime-order subgroup and nonidentity checks, and using the exact uncofactored verification equation with the other checks intact. In that setting the equation entails R's subgroup membership.
- `map_order_primary_guard` and `remove_complete_consumption` depend on retaining canonical re-encoding, byte equality against the full received input and the other applicable checks.

The explicit procedures remain normative. Agreement on the boundary and complete result leaves the internal execution of those checks unobserved. The historical campaign remains 18 killed and 3 survived out of 21. Author agreement is limited to the stated behaviors and reasoning. Certification, an independence finding, and independent replay of our executions by the author are outside that review. [Author's initial response](https://github.com/pipavlo82/cbap1-independent-review/issues/1).

## Our follow-up checks

The [E03 clarification](E03_CLARIFICATION.md) records a derived normative obligation and its partial evidence. The frozen matrix and its wording remain intact.

The pinned [author -01 release of inventory and tooling](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/commit/7a44fdd4ece423d9a79767ab8b59137d88ac6e2a) adds the inventory, corpus contract, validator invariants, three schemas, structural validator and schema tests. Its draft TXT is byte-identical to the frozen TXT. A Git comparison against the previous -00 documentation baseline found all 14 historical tracked paths other than the landing README unchanged. The two corpus trees are unchanged from the parent of the tooling commit.

| Check | Observation |
| --- | --- |
| Frozen matrix versus author inventory | 79 grouped statements and 96 predicate positions across 22 boundaries. B01–B22 align with steps 1–22. The P rows recur across five signed-object boundaries. Result properties, limits on inference and deployment obligations can lack standalone predicate IDs. |
| v1 negative assignment | All 182 IDs matched the prior B-row assignments. Three positive controls were excluded. |
| v2 negative targeting | 183 negative vectors label 95 of the 96 positions. B3.P03 is the required confirmation by re-encoding after outer deterministic conformance, without an independently reachable failure path. The extra v2 vector targets B6.P07, a position already targeted in v1. |
| Structural validation | Independently ran the author's unchanged tooling on Python 3.12.10. Schema tests passed. The validator accepted 185/185 v1 manifests and 186/186 v2 manifests. Independently rehashed the 555 v1 and 558 v2 checksum entries. |

The structural validator checks configuration pins, corpus schemas and invariants, artifact and context digests, and the consistency of declared expected states. The cold CBAP-1 verifier performs protocol verification on the artifact and typed local inputs and computes its own result. Its existing 185/185 v1 and 186/186 v2 comparisons concern all 17 result fields and are reported separately from structural checks. Neither targeted positions nor grouped agreement establish exhaustive coverage. See the [inventory crosswalk](INVENTORY_CROSSWALK.json) and [reproduction notes](REPRODUCE.md).

The author repository's live main resolved to `7a44fdd4ece423d9a79767ab8b59137d88ac6e2a` on 3 December 2026. The public heads, tags, releases and vector directory showed only v1 and v2. v3 publication was not observed and is outside this campaign. The filing-window controls remain tracked in [author issue #9](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/9). The map-pair cases remain tracked in [author issue #10](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/10). Uppercase IPvFuture was identified as a candidate in the [detailed review](https://github.com/pipavlo82/cbap1-independent-review/issues/1#issuecomment-7391868413).

Issue #1 remains open. The follow-up leaves the 95 frozen own vectors, the historic matrix, recorded corpus results and mutation artifacts intact.
