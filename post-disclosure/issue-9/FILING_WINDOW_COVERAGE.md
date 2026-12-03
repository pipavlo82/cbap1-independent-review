# CBAP-1 filing-window coverage follow-up

Observed on 2026-12-03. This note records the public issue #9 follow-up without changing the frozen verifier, the original 95-vector corpus, either author corpus, or any historical result.

## Author confirmation

[CryptoGeekPT confirmed](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/9#issuecomment-7378168580) that the filing-window coverage gap remains in negative-v2. All three positive controls in v2 use `verification_time == executed-at` and return `open`.

The author stated that v3 will add three positive controls built from the same positive bundle, changing only `verification_time`:

| Boundary | Expected `filing_window_status` |
|---|---|
| `executed-at - 1` | `not_open` |
| `filing_deadline - 1` | `open` |
| `filing_deadline` | `closed` |

The author also stated that the other 16 result members will remain unchanged and that this is a test-coverage extension, not a change to the Section 7.1 step 22 rule. Issue #9 remains open until v3 is published.

At this observation, the author repository publishes only `cbap1-01-negative-v1` and `cbap1-01-negative-v2`; author v3 is **NOT_PUBLISHED**. No v3 corpus is created or inferred here.

## Frozen independent controls

The original independent corpus already contains the same three boundary controls in [`stage1/own-vectors.json`](https://github.com/pipavlo82/cbap1-independent-review/blob/0e42b2bb0eaa5c468d550906e3b43bee28de09b0/stage1/own-vectors.json):

| Vector | `verification_time` | Bound | Observed status |
|---|---:|---|---|
| `not-open` | 119 | `executed-at` = 120 | `not_open` |
| `deadline-open` | 149 | `filing_deadline` = 150 | `open` |
| `deadline-closed` | 150 | `filing_deadline` = 150 | `closed` |

All three have empty reasons and the remaining 16 result members retain the positive-path values. They passed against the unchanged cold verifier in the original review and in the clean reproduction of the published review commit.

The Stage 1 seal predates issue #9 in the recorded chronology, but it is a local seal rather than an independently witnessed timestamp. This note therefore claims only frozen-corpus inclusion and reproduced behavior, not unaided independence or external proof of non-exposure.

[Issue #9](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/9) · [author negative-v2 commit](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/commit/382d63c43cfd2e66bad54bd819f333a4189cdcd0) · [independent review pin](https://github.com/pipavlo82/cbap1-independent-review/tree/0e42b2bb0eaa5c468d550906e3b43bee28de09b0)
