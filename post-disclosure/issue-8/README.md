# Local issue #8 follow-up

Read FINAL_REPORT_ADDENDUM.md. This is post-disclosure work, separate from frozen cold evidence. It reuses an existing cold vector; no extra vector was necessary because the disclosed construction was already present.

Reproduce against the already published exact checkout:

```sh
git clone https://github.com/pipavlo82/cbap1-independent-review.git base
git -C base checkout 0ac83c3a70bf40ec443d34d010d4264ad11757e3
python -B worker.py base/stage1 base/stage1/own-vectors.json rerun-healthy.json
python -B -O worker.py base/stage1 base/stage1/own-vectors.json rerun-optimized.json
python -B worker.py mutants/prefilter_malformed_key base/stage1/own-vectors.json rerun-prefilter.json
```

Healthy/optimized must match 95/95; the fault-injected copy matches 94/95 with only duplicate-malformed-key-entry differing. Use the three stage2/mutants survivor directories or duplicate_trust as the first path to worker.py to replay those controls. The worker requires only Python standard library plus the supplied verifier source, not cryptography.

run.py is the original local orchestration/acquisition script and assumes sibling audit workspaces. It is retained as provenance; use the portable worker commands for external reproduction. Source snapshots are GitHub issue API content, not secrets or credential headers. The ZIP manifest excludes itself and ZIP/checksum sidecars.
