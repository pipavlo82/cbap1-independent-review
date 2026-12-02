# Differential verification

Frozen stage1 verifier versus -01 corpus at commit65f3b7eea4be4727ed0c79bb88f56961b9f13b69: **185/185 complete 17-entry results match**, including182 negatives and3 positive controls. Repeated under Python -O:185/185. No implementation repair after author exposure. The corpus covers95 distinct negative target surfaces; that is the author's taxonomy, independently counted from manifests, not a claim of exhaustive reachable-input coverage.

Transport adapter stage2/differential.py converts the corpus's explicitly tagged JSON abstract values, preserving byte/text/integer distinctions, out-of-range integers, trust order, missing versus present null, and malformed map content. Nonhashable keys and bool/int dictionary collisions are retained as explicit pairs, not silently discarded. These adapter representations are not CBAP wire formats. Expected results are read only for comparison; verification uses the frozen implementation and independently supplied inputs.

Every artifact and context digest is checked against its manifest; every authority SHA matches the acquired exact -01 TXT. Author validator/schema/-00 inventory were not used. Raw expected/observed results and exceptions are in stage2/differential-initial.json and differential-optimized.json.

Source: https://github.com/CryptoGeekPT/draft-pinto-cbap-1/tree/65f3b7eea4be4727ed0c79bb88f56961b9f13b69/vectors/cbap1-01-negative-v1
