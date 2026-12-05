# Reproduce V3 research

Use an extracted copy of Evidence ZIP, not the original historical checkout. Python3.12 is required. The frozen corpus verifier is standard-library-only. New synthetic fixture generation/control replay additionally uses `cryptography==46.0.3`, installed in a disposable venv. The test seeds are public deterministic synthetic seeds, not operational keys.

```sh
python verify_manifest.py
python reproduce.py normal.json
python reproduce.py repeat.json
python -O reproduce.py optimized.json
python -I reproduce.py isolated.json
python -I -O reproduce.py isolated-optimized.json
python -m venv /tmp/cbap-v3-replay-env
/tmp/cbap-v3-replay-env/bin/pip install cryptography==46.0.3
/tmp/cbap-v3-replay-env/bin/python replay_controls.py controls-normal.json
/tmp/cbap-v3-replay-env/bin/python -O replay_controls.py controls-optimized.json
/tmp/cbap-v3-replay-env/bin/python -I replay_controls.py controls-isolated.json
/tmp/cbap-v3-replay-env/bin/python mutation_campaign.py
```

Repeat `replay_controls.py` without flags and with `-I -O` for the remaining two recorded modes. `independent.py` and `additional_boundaries.py` regenerate the new controls; they do not modify cold files. Expected corpus results are not used to implement their normative expectations. `mutation_campaign.py` copies original/previous mutant files into mutants/, applies six new physical variants and runs four worker processes. Allow several minutes. It records crashes separately and never awards a kill for an exception.

Expected: corpus220/220 with all17 fields,206negative/14positive,34new;95declared surfaces;200inputpairs;660manifest entries;558unchanged+102new. Control replay257 stable structured outcomes (including13 ambiguity observations),13Ed25519 ordered observations. Mutation classifications19semantic,4diagnostic,2trace-only,2equivalent survivors,0unexplained,0crashes. Frozen verifier/codec/Ed25519 hashes must equal FINAL_REPORT_EN.md.

The original author checkout was detached/clean at f989acd5166b74b8866ac116d262dc5fff9bbda0. The evidence ZIP includes its tracked source snapshot but excludes .git. historical-public.tar pins our previous bd5885f9635a9e31948c19a4378fe16d3e82b8d8 public research. All802 historical payloads are inventoried in HISTORICAL_COMPATIBILITY_MATRIX.json. Do not interpret included author tooling as executed: this review runs only our independent verifier.

Five modes were run on the corpus; Windows3.12 and Linux3.12 observations agree. Exact environment details are in provenance/ENVIRONMENT.json. No network is needed after the producer dependency is installed. Normal corpus replay requires no installed crypto package.

SHA256SUMS covers all evidence payloads except itself, Evidence ZIP, .git and Python caches. Verify before replay because generated results may be overwritten. The archive SHA is supplied in the sibling closure receipt to avoid self-hashing. First aggregation error and the initial raw220 output are retained in provenance/initial-reproduce.py and results/initial-normal.json.
