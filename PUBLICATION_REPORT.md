# Published CBAP-1-01 research package

This publication combines the frozen cold review, the scoped final audit, and a separately identified post-disclosure review of issue #8. Research and development were **AI-assisted with Codex**. This is not a security certification, production integration, adjudication service or claim of independent human operators.

Read [the final audit](FINAL_AUDIT.md), [79-row coverage audit](audit/TRACEABILITY.md), [surviving mutation analysis](MUTATION_AUDIT.md), [provenance limits](PROVENANCE_AUDIT.md), and [issue #8 addendum](post-disclosure/issue-8/FINAL_REPORT_ADDENDUM.md). Historical statements that a follow-up was local/unpushed describe its original capture; the user subsequently authorized this publication. None of those records has been edited.

The frozen implementation yields 95/95 own cases and 185/185 author cases matching full expected results. The physical campaign yields 18/21 KILLED and three conditional external-result survivors, explained in the audit. All 79 grouped normative rows are traced, but complete independent coverage is not established: 57 partial mappings, 15 without a direct cold vector, two scope reviews and five deployment requirements not executed.

Issue #8's malformed duplicate matching trust entry is already represented by duplicate-malformed-key-entry in the sealed 95; the unchanged verifier rejects it. A new, separately marked post-disclosure prefilter mutant is detected. The issue was publicly posted before the local cold seal; the record supports sealed inclusion and reported later access, not creation before public disclosure.

The seal verifies file identity, not independent timestamp attestation or non-exposure. The own producer shares encoding/hash helpers with the candidate verifier. The classification **independent-implementation-independent-vectors remains a candidate**, pending CryptoGeekPT's confirmation of independence and comparability.

[REPRODUCE.md](REPRODUCE.md) documents the automated checks. [LICENSE_REVIEW.md](LICENSE_REVIEW.md) records third-party license review. Frozen artifacts, original errors, reports, manifests and the existing public ZIP are unchanged. A separate release manifest/ZIP adds this publication material and issue #8 evidence. The private original ZIP is withheld because it contains raw cookies; the existing public exclusion and original digest remain visible.

No Guardian, VECA or ERC-8404 integration, author-repository change or issue creation accompanies this publication.
