# Offline CBAP-1 replay

Use Python 3.12.10. The supplied public inputs and the sealed verifier need only the standard library for this run. From the root of the combined evidence ZIP, run:

```sh
python -I -B cbap/replay.py --cold inputs/cold --upstream inputs/upstream --out normal-replay.json
python -I -B cbap/replay.py --cold inputs/cold --upstream inputs/upstream --out repeat-replay.json
python -I -B -O cbap/replay.py --cold inputs/cold --upstream inputs/upstream --out optimized-replay.json
```

For a fresh source replay, point --upstream and --cold at checkouts of the two commits in POST_DISCLOSURE_VALIDATION.md. Use LF checkout bytes (git -c core.autocrlf=false clone). The harness checks the two corpus tree IDs, inventory hashes, file bytes, historical outputs and import provenance. On success all three result files must have SHA-256 `0ed2b83287c82204a4686cfdc8c1f7b97b776cf72cc86a24b023c34b924970a4`. To verify the complete archive before and after replay with output outside the extracted tree, run its verify_replay.py.
