# Reproduce the published V3 research

From a clean clone of `pipavlo82/cbap1-independent-review`, checkout the publication commit and use Python3.12:

```sh
python -m venv /tmp/cbap-v3-env
/tmp/cbap-v3-env/bin/pip install cryptography==46.0.3
/tmp/cbap-v3-env/bin/python post-disclosure/negative-v3/replay_public.py
```

The wrapper verifies this publication manifest, the original ZIP SHA-256 and all2811 archived payload hashes. It extracts to disposable storage and runs five corpus modes, five control modes and all27 physical variants; outputs must equal the frozen results. No historical working-tree files are overwritten. `--quick` runs only normal corpus/control mode and explicitly reports mutations NOT_EXECUTED; research CI uses full mode.

Expected:220/220 corpus with all17 members,34/34 new;257 stable structured control observations (13 are ambiguity observations rather than normative passes) plus13 ordered Ed25519 probes. Mutations:19semantic,4diagnostic,2trace-only,2equivalent survivors. No unexplained survivors or crash kills. Allow several minutes; four local worker processes run the mutation campaign.

The unchanged archive also includes original commands in REPRODUCE.md, independent scripts, all physical source copies and raw observations. [ARCHIVE_REPRODUCE.md](ARCHIVE_REPRODUCE.md) is a convenient exact copy. Included author tooling is source provenance, not the implementation executed in this replay. A green research CI is not full normative/security certification.
