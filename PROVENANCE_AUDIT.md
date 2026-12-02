# Provenance and independence audit

`STAGE1_SEAL.json` SHA-256: `c8212d7fc8eafbe1d0df356681615d8ce281f2e4124036cbb0afcfb7fd29b2bc`.

Its local UTC field is `2026-12-02T20:51:04.339438+00:00`. It binds 19 files, including verifier, codec, Edwards arithmetic, the 95-vector corpus, test results, matrix and initial report. The 95-vector file digest is `0c993c5f016d0f5a4b7aee3cccb4dfb6afad2fbe629865885e01ea5eed4d9115`; verifier digest is `6d1c3d20110a8e54438e289dcb529922de4fabc392e7bea1fbddea46ecde207e`.

Local private verification matches all 19 sealed files. Public verification matches 18. `stage1/source/acquisition.json` is deliberately omitted because raw response headers contain cookies; audit/PUBLIC_EXCLUSIONS.json records its original digest. audit/acquisition.redacted.json is an explicitly unsealed derivative with all response headers removed. There is no claim that its hash matches the original.

The recorded author acquisition completion is later than the local seal (20:52:02 UTC). Completion time is not proof of first access. The working-session tool chronology reports sealing before fetching the author corpus, but this package supplies no independently trusted timestamp, external attestation or proof that earlier exposure was impossible. Local hash consistency is established; externally proven chronology/non-exposure is not.

The implementation and own vectors were produced with Codex assistance from the -01 text according to that recorded procedure. The own vector generator shares codec/hash helpers with the candidate implementation, creating a correlated-error risk. It is independently produced relative to the author corpus under the reported procedure, not an independently implemented oracle for every primitive. New audit probes and author comparisons are explicitly post-exposure.

Candidate classification: `independent-implementation-independent-vectors`. Final classification is withheld pending the author's confirmation of the intended independence criteria and result comparability. There is no claim of independent human operators from separate keys and no claim of a second independent human review.

The unchanged private original archive SHA-256 is `9b9178f969ccfbcd59bc926307e1d8a3466fca5617be5279896ffa2e5b70f479`. It is not the public ZIP and must not be uploaded as a substitute: it includes the withheld headers.
