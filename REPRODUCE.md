# Reproduce the published research

Use Python 3.12 and the exact Git commit linked with the publication. AI-assisted development and shared fixture helpers are disclosed; successful reproduction is not security certification or proof of operator independence.

```sh
git clone https://github.com/pipavlo82/cbap1-independent-review.git
cd cbap1-independent-review
# git checkout <exact-publication-commit>
python -m venv .venv
# POSIX: source .venv/bin/activate
# PowerShell: .venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python -B reproduce_release.py
```

The release runner checks RELEASE_MANIFEST.json, the unchanged original PUBLIC_MANIFEST.json and stage-1 seal; runs the frozen 95 own and 185 author vectors normally and with -O; reruns all 21 physical mutants against 283 cases each and compares the full historical differences; reruns the 70 audit probes for eight candidates; and checks issue #8 and the retained ZIP hashes/internal manifests. Expected mutation outcome: 18 KILLED, 3 SURVIVED, no crashes. A surviving variant is expected evidence, not a green security claim.

Only ignored replay_output is written. The issue-8 faulty prefilter control must yield 94/95, with the already existing duplicate-malformed-key-entry as its sole disagreement. The healthy verifier must yield 95/95 and cpo_invalid for that case. No code changes or test regeneration are used to make historical results pass.

GitHub Actions runs the same command with read-only repository permission, pinned action commits and Python 3.12. Dependency installation uses the network; tests are offline. The final console log includes machine-readable results. CI is a reproduction check, not independent human review or author confirmation.

The unchanged original *public* ZIP remains package/cbap1-independent-review-evidence.zip, SHA-256 12bab43ff79ded71ea1e466bd22f51ff70d64e41f55e8039ddc9b433f7abef92. The older private archive is deliberately not distributed: it contains response cookies. audit/PUBLIC_EXCLUSIONS.json documents the one omitted sealed file. Do not confuse the two archives.

The additional publication ZIP release/cbap1-review-with-issue8-ci.zip includes the CI runner, post-disclosure evidence and original public ZIP. Its payload is checked by RELEASE_MANIFEST.json (which excludes itself and release/ to avoid self-reference). SHA256SUMS.txt beside it records the archive digest. Existing historical manifests remain unchanged; they cover their original scopes, not newly added files.
