# CBAP-1-01 independent cold review

Research by Pavlo Shtomko with Codex assistance. The implementation, fixture generation, and this audit were AI-assisted. This is an offline research verifier, not a production authorization service.

**Proposed classification only:** `independent-implementation-independent-vectors`. Independence and comparability require confirmation by CryptoGeekPT, the specification author. No endorsement or final classification is claimed.

Read [FINAL_AUDIT.md](FINAL_AUDIT.md), [mutation analysis](MUTATION_AUDIT.md), [provenance limits](PROVENANCE_AUDIT.md), and the [79-row traceability audit](audit/TRACEABILITY.md). The [review request](REVIEW_REQUEST.md) is prepared for the author; its inclusion does not mean it has been sent or accepted.

## Results and limitations

- Frozen implementation: 95/95 own vector results and 185/185 author vector results agree, including full result objects. Replayed normally and with Python optimization.
- Three original surviving physical mutations have conditional external-result equivalence through retained guards or the uncofactored verification equation. This does not establish identical internal execution or permission to remove normative guards.
- All 79 grouped matrix rows are accounted for: 57 partial cold-case mappings, 15 without a direct cold vector, 2 scope-only reviews, and 5 deployment requirements not executed. **Complete independent coverage is not established.**
- The additional 70 audit probes are post-exposure tests, not part of the frozen 95-vector cold corpus.
- All 185 author vector triplets (555 files) and their SHA256SUMS were refetched at the exact pinned commit and matched. See [per-vector hashes](audit/AUTHOR_VECTOR_INDEX.json).
- Stage 1 has a local hash/time seal, not an externally trusted timestamp. Public bytes verify 18 of 19 sealed files. One raw HTTP-header file is withheld because it contains cookies; its original digest and a header-free replacement are disclosed.
- Fixture generation shares CBOR and hash helpers with the verifier. Author-independent creation is not the same as an independent implementation of the test oracle.

## Reproduce

Use Python 3.12 (audit used 3.12.10). In a disposable checkout or extracted evidence directory:

```sh
python -m venv .venv
# Activate the environment using your platform's normal command.
python -m pip install -r requirements.txt
python -B replay_public.py
```

The runner verifies the payload manifest and seal, reruns 95 and 185 vectors normally and with `-O`, and runs the new audit probes against the original and seven physical variants. Outputs go to ignored `replay_output/`; historical files are not overwritten. No network is needed after dependency installation.

`python -B audit/verify_sources.py` is an optional online source recheck; run it in a disposable copy because it replaces the audit acquisition index. The older scripts in `stage1/` and `stage2/` may overwrite their historical default output paths if called without an explicit destination; use the public runner instead.

## Evidence layout

`stage1/` retains the frozen cold source, 95 own vectors, initial mistakes, normative matrix and source document. `stage2/` retains differential data, physical mutant source trees, failures and author vectors. `historical/` contains original reports without retrospective edits. New conclusions are in the root reports and `audit/`.

Download [the evidence ZIP](package/cbap1-independent-review-evidence.zip) and verify its [SHA-256](package/SHA256SUMS.txt). `PUBLIC_MANIFEST.json` covers every research payload file except itself, `.git`, `.venv`, replay outputs and the package directory. The ZIP contains that payload and manifest; its digest is outside the ZIP to avoid self-reference.

This repository is separate from RVR, Guardian, VECA and ERC-8404. No integration, production grant capability, adjudication, verdict or independence of human operators is claimed. See [third-party notices](THIRD_PARTY_NOTICES.md).
