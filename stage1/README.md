# Frozen first-stage implementation

Import `verify` from verifier.py and call verify(raw, verification_time, expected_atp, trust). It returns the closed CBAP-1 result and never dispatches execution. See vectors.py for the non-normative $bytes/$map JSON transport. Deterministic synthetic signing seeds are public test material, never operational keys.

Do not overwrite this stage after the seal. Differential adaptations and revisions belong in stage2. Exact fetched sources remain byte-preserved. Newly authored files use UTF8/LF.
