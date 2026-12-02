# Retained initial errors and differences

1. Initial own corpus run:82/83 full-result matches. The expected result for 4097-byte Authorization agent-id incorrectly named B6. Unchanged verifier returned B8 and binding invalid. Corrected own expectation from the text, retained initial source/corpus/result. This is not an author/specification defect.
2. Cold self-review found lowercase-only IPvFuture v in the initial parser. RFC3986's ABNF literal is case-insensitive, whereas the draft separately requires lowercase https. Corrected to v/V and added a positive test before author exposure. Initial verifier is retained. No author vector caused this repair.
3. The default Python lacked cryptography during environment discovery (ModuleNotFoundError). Fixture tests used the existing Python3.12.10 environment with cryptography50.0.2. This did not affect the standard-library-only verifier. An exploratory nonexistent-file inspection also returned a shell error; no test result was derived from it.
4. One progress message mistyped the stage1 seal digest. It was immediately corrected in conversation. The machine seal and acquisition record always contained c8212d7fc8eafbe1d0df356681615d8ce281f2e4124036cbb0afcfb7fd29b2bc.
5. Frozen first implementation versus author corpus:185/185 matches, zero result differences, zero exceptions. No post-exposure verifier repair was needed.
6. Three physical single-guard mutations survived the finite output corpus. Their exact sources/results remain in stage2/mutants. They are not counted as killed. See MUTATION_REPORT.md for surviving backstops and limits.

No original result file was rewritten to erase a failure. Stage1 remains sealed; later adapters, supplemental tests and reports live separately.

A final-report formatting pass corrected missing Markdown list spaces and a Windows default-codepage read that garbled punctuation. The earlier archive and its successful executable replay receipt remain separate; the final archive uses corrected UTF-8 report bytes. Frozen stage1 and verifier bytes were not changed.
