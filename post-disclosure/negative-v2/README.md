# Replay negative-v2 from this repository

The post-disclosure check reproduces all 186 published results against the frozen verifier, including the single new B6.P07 case. It compares the 185 inherited results with the original recordings. [Full report](POST_DISCLOSURE_VALIDATION.md)

From the root of a clean clone of this repository, run the following in Bash with Python 3.12.10 and Git. Fetch the public corpus once. All subsequent steps run locally.

```bash
set -euo pipefail
review="$(pwd)"
work="$(mktemp -d)"
git -c core.autocrlf=false clone --quiet https://github.com/CryptoGeekPT/draft-pinto-cbap-1.git "$work/upstream"
git -C "$work/upstream" -c core.autocrlf=false checkout --quiet --detach 382d63c43cfd2e66bad54bd819f333a4189cdcd0
cd post-disclosure/negative-v2
sha256sum --check SHA256SUMS
for mode in normal repeat optimized; do
  flags=(-I -B)
  if [[ "$mode" == optimized ]]; then flags+=(-O); fi
  python "${flags[@]}" replay.py --cold "$review" --upstream "$work/upstream" --out "$work/$mode.json"
  cmp "$mode.json" "$work/$mode.json"
done
```

SHA256SUMS covers the six original follow-up payloads in this directory. REPRODUCE.md retains the paths from the reviewed evidence archive. The repository-level workflow repeats the source-based checks above. The recorded outputs are expected to be byte-identical across all three runs.
