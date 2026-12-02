# Provenance and exposure boundary

Source TXT: abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279.
Stage1 seal: c8212d7fc8eafbe1d0df356681615d8ce281f2e4124036cbb0afcfb7fd29b2bc; local clock 2026-12-02T20:51:04.339438+00:00. This is a local digest/time record, not a trusted external timestamp or a proof of human independence.

Stage1 contains the first independent implementation, its own fixture producer and all cold corrections. It remains byte-identical to the seal after author-vector testing. The Python CBOR and Ed25519 verification implementations were authored here from mathematical rules and the specification; no author validator or schema was copied, translated or imported. Fixture signing uses cryptography50.0.2; the verifier itself uses the standard library.

Author content first acquired after the seal: only vectors/cbap1-01-negative-v1 at Git commit65f3b7eea4be4727ed0c79bb88f56961b9f13b69. 555 checksum-listed artifact/context/manifest files plus README and SHA256SUMS were downloaded. All555 listed digests match. The package's source-text hash matches ours. The -00 inventory/schema/validator were neither acquired nor used. The repository itself was not cloned or modified. Main was read back at the same commit after the campaign. Sources and upstream vector bytes retain exact received line endings; authored technical text uses LF.

The review is AI-assisted, same-author independent implementation, not an independent human audit. No delegation/subagents were used. No Guardian, VECA or ERC-8404 integration, execution grant, external issue, push or publication occurred. Protocol results are not adjudication or operational authorization decisions.

All public signing seeds in vectors.py and extra_tests.py are deterministic synthetic test material. Do not reuse them operationally.
