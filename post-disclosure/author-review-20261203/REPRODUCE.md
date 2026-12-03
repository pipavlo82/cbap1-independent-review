# Reproduce the author review follow-up

Use Git, Bash (including Git Bash on Windows) and Python 3.12.10. Start from a clean checkout of this review repository at the commit containing this directory. Keep clones, virtual environments and generated results outside the review checkout.

## Pins and documentation manifest

```sh
set -eu
review=$(pwd)
scratch=$(mktemp -d)
follow=post-disclosure/author-review-20261203
(cd "$follow" && sha256sum -c SHA256SUMS)
git diff --exit-code 0e42b2bb0eaa5c468d550906e3b43bee28de09b0 HEAD -- stage1 audit/TRACEABILITY.json
git diff --name-status dbef3ee7404446c68f2dde6849edd96dd546d043 HEAD
git -c core.autocrlf=false clone https://github.com/CryptoGeekPT/draft-pinto-cbap-1.git "$scratch/author"
git -C "$scratch/author" checkout --detach 7a44fdd4ece423d9a79767ab8b59137d88ac6e2a
cmp stage1/source/draft-pinto-cbap-1-01.txt "$scratch/author/authority/draft-pinto-cbap-1-01.txt"
git -C "$scratch/author" diff --exit-code HEAD^ HEAD -- vectors
git -C "$scratch/author" diff --exit-code --diff-filter=DMT \
  df2275a9fc4beb56ccccde0068576b08d5328c9d HEAD -- . ':!README.md'
```

The review diff should list five additions within this follow-up. The frozen and author corpus diffs should be empty. The final author diff checks deleted, modified or type-changed historical paths and excludes the landing README.

## Author structural tooling and crosswalk

```sh
cd "$scratch/author"
python -m venv "$scratch/author-env"
if test -d "$scratch/author-env/Scripts"; then
  author_python="$scratch/author-env/Scripts/python.exe"
else
  author_python="$scratch/author-env/bin/python"
fi
"$author_python" -m pip install -r requirements-01-v1.0.txt
"$author_python" -B tests/test_schema_01_v1.py
for version in 1 2; do
  corpus="vectors/cbap1-01-negative-v$version"
  (cd "$corpus" && sha256sum -c SHA256SUMS)
  "$author_python" -B src/cbap1_validator_01_v1.py "$corpus"/manifests/*.json > "$scratch/structural-v$version.log"
  grep -c '^VALID ' "$scratch/structural-v$version.log"
done
```

Expected counts are 185 and 186, with `C4_RESULT=PASS` from the schema tests. Python 3.12.10 on Windows resolved `typing-extensions==4.16.0` transitively, in addition to the author's five direct pins.

The following check derives the predicate IDs from the pinned inventory headings, expands the eight shared P headings at each of B6–B10, compares their counts to the manifest labels and checks the prior B-row assignments. The crosswalk's secondary row links are editorial references for review against the pinned matrix and draft.

```sh
cd "$review"
python -B - "$scratch/author" <<'PY'
from collections import Counter
import json
from pathlib import Path
import re
import sys

author = Path(sys.argv[1])
data = json.loads(Path("post-disclosure/author-review-20261203/INVENTORY_CROSSWALK.json").read_bytes())
trace = json.loads(Path("audit/TRACEABILITY.json").read_bytes())
frozen_ids = re.findall(r"(?m)^\|([BEPSTURD]\d{2})\|", Path("stage1/NORMATIVE_MATRIX.md").read_text())
assert frozen_ids == [row["matrix_row"] for row in data["grouped_matrix_crosswalk"]]
assert len(set(frozen_ids)) == 79
inv = (author / data["sources"]["author_inventory"]["path"]).read_text(encoding="utf-8")
positions = set(re.findall(r"(?m)^\*\*(B\d+\.P\d+) - ", inv))
signed = re.findall(r"(?m)^\*\*(P\d+) - ", inv)
positions.update(f"B{boundary}.{p}" for boundary in range(6, 11) for p in signed)
catalog = {p["id"]: p for p in data["position_catalog"]}
assert positions == catalog.keys() and len(positions) == 96
assert len({p.split(".")[0] for p in positions}) == 22
assert {p for p in positions if not catalog[p]["independent_negative_target"]} == {"B3.P03"}
for version, count in [(1, 185), (2, 186)]:
    directory = author / f"vectors/cbap1-01-negative-v{version}/manifests"
    cases = [json.loads(p.read_bytes()) for p in directory.glob("*.json")]
    negative = [c for c in cases if c["class"] == "verifier-negative"]
    hits = Counter(c["target_surface"] for c in negative)
    assert len(cases) == count and len(negative) == count - 3
    assert positions - hits.keys() == {"B3.P03"}
    assert all(catalog[p][f"negative_v{version}_vectors"] == hits[p] for p in positions)
    if version == 1:
        for r in trace["rows"]:
            if r["id"].startswith("B"):
                prefix = f"B{int(r['id'][1:])}."
                assert sorted(r["author_vector_refs"]) == sorted(
                    c["vector_id"] for c in negative if c["target_surface"].startswith(prefix)
                )
print("79 grouped rows, 22 boundaries, 96 positions, 95 targeted positions, 182 v1 B-row matches")
PY
```

## Historical verifier replay and E03

Use the repository's [release instructions](../../REPRODUCE.md) to install the review dependencies in a separate environment and run `python -B reproduce_release.py` with that environment active. Expect 95/95 own vectors, 185/185 v1 complete results, 18 killed and 3 surviving mutants, and the preserved issue #8 controls.

```sh
python -B stage1/run_tests.py "$scratch/e03-normal.json"
python -B -O stage1/run_tests.py "$scratch/e03-optimized.json"
python -B audit/probe_worker.py "$review/stage1" "$scratch/e03-healthy-probes.json"
git -C "$scratch/author" worktree add --detach "$scratch/corpus" 382d63c43cfd2e66bad54bd819f333a4189cdcd0
for mode in normal repeat optimized; do
  flags=(-I -B)
  if test "$mode" = optimized; then flags+=(-O); fi
  python "${flags[@]}" "$follow/../negative-v2/replay.py" --cold "$review" \
    --upstream "$scratch/corpus" --out "$scratch/v2-$mode.json"
  cmp "$scratch/v2-$mode.json" "$follow/../negative-v2/$mode.json"
done
git status --porcelain
```

Read the four observations in [E03 clarification](E03_CLARIFICATION.md) by their exact case names. The two own-report runs write outside the checkout. Each v2 replay should match 186/186 full results and the corresponding published report bytes. The normal, repeat and optimized report SHA-256 is `0ed2b83287c82204a4686cfdc8c1f7b97b776cf72cc86a24b023c34b924970a4`. The repository's general reproduction CI covers the historical release. The path-filtered v2 workflow is separate from the local v2 replay above.
