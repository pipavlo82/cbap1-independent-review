import json,hashlib,zipfile,datetime,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent;A=R.parent/'cbap1-01-final-audit-20261202';P=A/'public'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,s): (R/n).write_text(s.strip()+'\n',encoding='utf-8',newline='\n')
write('FINAL_REPORT_ADDENDUM.md','''# CBAP-1-01 issue #8: post-disclosure review addendum

Classification: **post-disclosure review**. Date: 2026-12-02. Local only; no push, issue comment or author contact for this follow-up.

This addendum does not amend the frozen implementation, 95-vector corpus, initial report, seal, published audit or their hashes. The earlier public package was published before this follow-up request at commit `0ac83c3a70bf40ec443d34d010d4264ad11757e3` in pipavlo82/cbap1-independent-review.

## Disclosed issue and normative interpretation

[Author issue #8](https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/8) reports a gap in cbap1-01-negative-v1: a valid matching trust entry plus a second matching entry whose key-value is not a valid COSE_Key. The author reports that v1 remains frozen and plans a successor v2. No v2 was acquired for this review. The issue was open with no comments at acquisition; the exact API snapshots and hashes are under sources/.

The -01 text's Section 7 signed-object procedure, P07, requires counting role/kid matches before checking the selected key's structure. Thus two matching entries must fail even if one has a malformed key. This is a corpus coverage issue reported by the author, not evidence that the normative rule is absent or that the unchanged cold verifier is defective.

## Already covered by the sealed 95

**VERIFIED:** the existing `duplicate-malformed-key-entry` is exactly the disclosed construction. It is index 17 (zero based; eighteenth record) in `stage1/own-vectors.json`. The generator at `stage1/vectors.py:76` appends a copy of the first issuer-role trust entry with the same entry-kid and key-value changed to null. The original valid entry remains. The signed CPO and all other input bytes remain those of the valid positive fixture.

The own-corpus SHA-256 is `0c993c5f016d0f5a4b7aee3cccb4dfb6afad2fbe629865885e01ea5eed4d9115`; it is bound by the existing stage-1 seal SHA-256 `c8212d7fc8eafbe1d0df356681615d8ce281f2e4124036cbb0afcfb7fd29b2bc`. SEALED_CASE_REFERENCE.json includes the exact encoded record, index and separately defined semantic-record digest. These are references to existing bytes, not a new cold vector.

The frozen verifier first forms all role/kid matches at verifier.py:77, requires len(matches)==1 at line 78, then validates the key structure at line 79. It fails at CPO boundary B6 / trust resolution P07 with reasons `["cpo_invalid"]`, matching the full original 17-field expectation. The audit's existing matrix rows P07 and T03 already cite this named test.

Coverage is demonstrated for this concrete null-key duplicate at the CPO boundary. It is not a claim that every malformed-key representation or every signed-object role has its own independent negative vector.

## Reproduction and causal control

Every run used the unchanged sealed 95-case corpus. A new worker uses a small independent JSON unpacker and compares complete expected objects. No fixture regeneration or cold-code edits occurred.

| Candidate | Matching results / 95 | Disclosed case |
|---|---:|---|
| Unchanged cold verifier | 95 | Reject, cpo_invalid |
| Unchanged cold verifier, Python -O | 95 | Reject, cpo_invalid |
| remove_R_prime_only | 95 | Reject, cpo_invalid |
| map_order_primary_guard | 95 | Reject, cpo_invalid |
| remove_complete_consumption | 95 | Reject, cpo_invalid |
| Existing duplicate_trust mutant | 94 | Wrongly accepts, empty reasons |
| New post-disclosure prefilter_malformed_key mutant | 94 | Wrongly accepts, empty reasons |

The new physical mutant validates COSE_Key structure inside the match filter, before counting. Only its isolated copy changes; MUTATION_DEFINITION.json records exact old/new source and hashes. Its only mismatch among these 95 is duplicate-malformed-key-entry. The valid positive control still matches for every candidate. The pre-existing duplicate_trust mutant changes uniqueness from ==1 to >=1; its original historical results already list this same test as a killing counterexample. That older mutation is not identical to prefiltering, but both wrongly collapse the two-match situation here.

## Relationship to the three survivors

**No causal connection demonstrated.** R subgroup checking, early CBOR map-order checking and complete-input-consumption checking do not change trust-entry counting. All three survivor variants still reject the case. The matching malformed entry is rejected by P07 before the CPO signature subgroup check. The new prefilter mutant isolates the trust-resolution mistake described by the author.

This finding does not convert a survivor to killed, change the historical mutation totals, or justify backfilling the post-disclosure control into the cold stage.

## Provenance limits and unchanged evidence

The issue's public creation timestamp is 2026-12-02T20:02:43Z, earlier than the local stage-1 seal at 20:51:04Z. The recorded working-session read of the issue occurred after the completed cold review and publication, with the snapshot acquired at 21:22:39Z. **Do not call this a vector created before public disclosure.** The established fact is its presence in the unchanged sealed 95. The local seal and self-recorded chronology do not independently prove non-exposure to an already public issue.

The earlier final audit already states this limitation. The proposed independent-implementation-independent-vectors classification remains pending the specification author's confirmation; this addendum does not finalize it.

Byte comparison preserved all 711 original local files and all 746 public checkout payload/package files. The published branch remains `0ac83c3a70bf40ec443d34d010d4264ad11757e3`. The original private ZIP and published ZIP were not replaced. No new push was performed for this addendum.

## Status

- VERIFIED: the disclosed concrete construction is in the sealed 95 and is correctly rejected by the unchanged verifier, normally and with -O.
- VERIFIED: it distinguishes the new prefilter fault and the older duplicate-count fault; it does not distinguish the three surviving mutations.
- UPSTREAM_REPORTED: v1 corpus omission and planned v2; no new exhaustive v1 audit or v2 evaluation is claimed here.
- NOT_ESTABLISHED: exhaustive coverage of all trust-resolution faults, independently proven exposure chronology, final author-confirmed research classification.
''')
write('README.md','''# Local issue #8 follow-up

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
''')
save=lambda n,d:write(n,json.dumps(d,indent=2))
remote=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).strip()
assert remote.split()[0]=='0ac83c3a70bf40ec443d34d010d4264ad11757e3'
assert not subprocess.check_output(['git','status','--porcelain'],cwd=P,text=True).strip()
pubreceipt=dict(repository='https://github.com/pipavlo82/cbap1-independent-review',commit=remote.split()[0],public=True,archive_sha256=sha(P/'package/cbap1-independent-review-evidence.zip'),fresh_remote_clone_replay=json.loads((A/'published-replay/replay_output/SUMMARY.json').read_bytes()),followup_no_push=True)
(A/'PUBLICATION_VERIFICATION.json').write_text(json.dumps(pubreceipt,indent=2)+'\n',encoding='utf-8',newline='\n')
save('PUBLICATION_BOUNDARY.json',dict(previous_publication_commit=remote.split()[0],current_remote=remote,working_tree_clean=True,followup_pushed=False))
files={p.relative_to(R).as_posix():sha(p) for p in sorted(R.rglob('*')) if p.is_file() and p.suffix!='.zip' and p.name not in ['MANIFEST.json','SHA256SUMS.txt'] and '__pycache__' not in p.parts}
save('MANIFEST.json',files)
archive=R/'cbap1-issue8-post-disclosure-evidence.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for n in list(files)+['MANIFEST.json']:z.write(R/n,n)
with zipfile.ZipFile(archive) as z:
 for n,h in files.items():assert hashlib.sha256(z.read(n)).hexdigest()==h
write('SHA256SUMS.txt',sha(archive)+'  '+archive.name)
print('Follow-up ZIP',sha(archive),'payloads',len(files))
# Append operational truth without rewriting historical claims or storing secrets.
memory=Path('D:/PAVLO HQ/AI Memory Palace')
event='''\n\n## 2026-12-02 - CBAP-1 final audit publication and issue #8 follow-up

User authorized a separate public repo. Published https://github.com/pipavlo82/cbap1-independent-review main 0ac83c3a70bf40ec443d34d010d4264ad11757e3 before the later issue #8 no-push request. Public archive SHA256 12bab43ff79ded71ea1e466bd22f51ff70d64e41f55e8039ddc9b433f7abef92; 742 payloads plus manifest, clean archive and fresh GitHub-clone replay passed own95/author185 normal and -O plus all eight 70-probe candidate expectations. Repo clean. No author contact, issue or integration. Local public checkout D:/PAVLO HQ/Workspaces/cbap1-01-final-audit-20261202/public. Publication receipt in parent PUBLICATION_VERIFICATION.json.

Audit narrows old claims: 79 grouped rows traced, 57 partial cold mappings/15 no direct cold vector/2 scope reviews/5 deployment not executed. Three survivors conditionally externally equivalent through retained gates/equation, not permission to remove explicit normative checks. All185 author triplets and SHA256SUMS refetched at65f3b7eea4be4727ed0c79bb88f56961b9f13b69 matched. Local seal is not independent timestamp/non-exposure proof. Private original unchanged; raw acquisition headers contain cookies, so public copy omits that one sealed file explicitly and provides header-free derivative. Public18/19 seal files; private19/19. Never upload original private ZIP. Candidate independent-implementation-independent-vectors remains pending author confirmation.

User then requested issue #8 post-disclosure review with NO PUSH. Read https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/8 after review/publication. Disclosed valid plus malformed matching trust entry is ALREADY in frozen95: duplicate-malformed-key-entry index17, generator vectors.py:76, matrix P07/T03. Unchanged verifier rejects cpo_invalid,95/95 normal/-O. Three survivors also reject. Historical duplicate_trust mutant already killed by this exact case. New isolated post-disclosure prefilter_malformed_key mutant accepts and matches94/95 (only this case differs), confirming test discrimination. No cold files changed, no new cold vectors, no follow-up push. Issue was publicly created20:02:43Z, earlier than local seal20:51:04Z: do NOT claim pre-public-disclosure creation; only unchanged sealed inclusion and reported late access. Local addendum D:/PAVLO HQ/Workspaces/cbap1-01-issue8-post-disclosure-20261202/FINAL_REPORT_ADDENDUM.md; portable worker, snapshots, results and evidenceZIP alongside it. Follow-up ZIP SHA256 '''+sha(archive)+'''. All711 original files and746 public files preserved.
'''
for rel in ['Topics/CBAP-1 Cold Review.md','CURRENT_HANDOFF.md','SESSION_LOG.md','WORKSPACE_MAP.md','Repositories/Local Worktrees.md','Repositories/Pavlo GitHub.md','Repositories/Trustless AI.md']:
 p=memory/rel
 with p.open('a',encoding='utf-8',newline='\n') as f:f.write(event)
print('Memory updated; no push performed.')
