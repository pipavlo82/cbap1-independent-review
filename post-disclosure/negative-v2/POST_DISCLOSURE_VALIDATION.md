# CBAP-1 negative-v2 against the sealed cold verifier

**186/186 complete verifier results matched** in normal Python, a fresh repeat and Python -O. The corpus has 183 negatives, 3 positive controls and 166 distinct artifact/context pairs (90 distinct artifacts and 79 distinct contexts). Repeating the corpus produced 558 executions. One vector ID is new relative to v1.

**Post-disclosure validation.** CryptoGeekPT published the regression case after the original cold review and issue #8. Its input and expected result were public before this replay. The original Stage 1 seal, the earlier cold case and the v1 review retain their original provenance. This follow-up measures agreement for published inputs.

| Input | Pin |
|---|---|
| CryptoGeekPT/draft-pinto-cbap-1, negative-v2 | 382d63c43cfd2e66bad54bd819f333a4189cdcd0 |
| Parent with negative-v1 | 65f3b7eea4be4727ed0c79bb88f56961b9f13b69 |
| pipavlo82/cbap1-independent-review | 0e42b2bb0eaa5c468d550906e3b43bee28de09b0 |
| Stage 1 seal SHA-256 | c8212d7fc8eafbe1d0df356681615d8ce281f2e4124036cbb0afcfb7fd29b2bc |
| Cold verifier SHA-256 | 6d1c3d20110a8e54438e289dcb529922de4fabc392e7bea1fbddea46ecde207e |
| Normative draft TXT SHA-256 | abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279 |
| v1 inventory SHA-256 | 3bc031133bd6c56d03ca0a15dd3dbea5575ff7b0584df78f7b590670ea8ecc36 |
| v2 inventory SHA-256 | 025db6368d7ade4e53cbe15d41226b19786a0c06da9c4b78e678150fdc6bb79a |

The complete upstream v1 directory has Git tree `a17071d75f9c0643dcf2e013c1f998621c277de2` in both commits. The offline replay reconstructs the tree from file bytes and checks v2 against tree `7091b65b613823cde755d1b1c10ced4eceecb64f`. All 555 historical artifacts, contexts and case manifests matched byte for byte across v1, their v2 counterparts and the copy in the published cold review. Both historical differential recordings matched the current full outputs on all 185 inherited IDs.

The sole addition is the artifact, context and manifest for `b6-p07-duplicate-matching-malformed-key` (B6.P07). Artifact SHA-256 `04e2ab888b7e762b90bb7057c5210b629c04f2301c6c42ef9b2f9cb5db2668b1`. Context SHA-256 `b0fc4344f4f284369b6e78ff8020ab41d90b301e0397c13bf4a3dc7c0afcd048`. The sealed verifier returned the single reason `cpo_invalid`. All 17 result fields, including the reason list, matched the published expectation. The case manifest and output for every ID are available in the offline inputs and normal.json.

The harness verifies the Stage 1 modules and the Stage 2 transport adapter before import, checks their loaded paths, rehashes artifact/context pairs and compares typed JSON results. Checks run under -O as well. Corpus agreement establishes behavior for these inputs. It confers no execution authorization. Production HOLD.

[Author corpus commit](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/commit/382d63c43cfd2e66bad54bd819f333a4189cdcd0) · [Pinned independent review](https://github.com/pipavlo82/cbap1-independent-review/tree/0e42b2bb0eaa5c468d550906e3b43bee28de09b0) · [Issue #8](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/8)
