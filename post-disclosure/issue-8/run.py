import sys,json,subprocess,hashlib,datetime,shutil,zipfile
from pathlib import Path
R=Path(__file__).resolve().parent;A=R.parent/'cbap1-01-final-audit-20261202';P=A/'public';O=R.parent/'cbap1-01-cold-review-20261202'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,data):
 p=R/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')
before={p.relative_to(O).as_posix():sha(p) for p in O.rglob('*') if p.is_file()}
published={p.relative_to(P).as_posix():sha(p) for p in P.rglob('*') if p.is_file() and '.git' not in p.relative_to(P).parts}
source=R/'sources';source.mkdir(exist_ok=True)
# Read-only acquisition. No issue comment, repository mutation or push.
for endpoint,name in [('issues/8','issue-8.json'),('issues/8/comments','comments.json')]:
 result=subprocess.run(['gh','api','repos/CryptoGeekPT/draft-pinto-cbap-1/'+endpoint],capture_output=True,check=True)
 (source/name).write_bytes(result.stdout)
save('sources/ACQUISITION.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),classification='post-disclosure review',issue_url='https://github.com/CryptoGeekPT/draft-pinto-cbap-1/issues/8',issue_sha256=sha(source/'issue-8.json'),comments_sha256=sha(source/'comments.json'),earlier_publication_commit='0ac83c3a70bf40ec443d34d010d4264ad11757e3'))
vectors=json.loads((P/'stage1/own-vectors.json').read_bytes());case=next(v for v in vectors if v['name']=='duplicate-malformed-key-entry')
save('SEALED_CASE_REFERENCE.json',dict(corpus_sha256=sha(P/'stage1/own-vectors.json'),seal_sha256=sha(P/'STAGE1_SEAL.json'),case_index_zero_based=vectors.index(case),case=case,case_record_sha256=hashlib.sha256(json.dumps(case,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),record_digest_encoding='UTF-8 JSON sort_keys=True separators comma/colon ensure_ascii=False; semantic record digest, not byte substring',generator_location='stage1/vectors.py:76',verifier_location='stage1/verifier.py:77-80'))
# A new, explicitly post-disclosure physical mutation models the disclosed faulty algorithm.
d=R/'mutants/prefilter_malformed_key';d.mkdir(parents=True,exist_ok=True)
for n in ['codec.py','edwards.py','verifier.py']:shutil.copyfile(P/'stage1'/n,d/n)
path=d/'verifier.py';src=path.read_text(encoding='utf-8');old="matches=[e for e in trust if e['role']==role and e['entry-kid']==protected[4]]"
new="matches=[e for e in trust if e['role']==role and e['entry-kid']==protected[4] and isinstance(e['key-value'],(dict,Map)) and fixed(keyget(e['key-value'],1),1) and fixed(keyget(e['key-value'],-1),6) and bs(keyget(e['key-value'],-2),32) and fixed(keyget(e['key-value'],3,-19),-19)]"
assert src.count(old)==1;path.write_text(src.replace(old,new),encoding='utf-8',newline='\n')
save('MUTATION_DEFINITION.json',dict(classification='post-disclosure negative control',file='verifier.py',old=old,new=new,original_sha256=sha(P/'stage1/verifier.py'),mutant_sha256=sha(path)))
out=R/'results';out.mkdir(exist_ok=True);summary=[]
candidates={'healthy':P/'stage1',**{n:P/'stage2/mutants'/n for n in ['remove_R_prime_only','map_order_primary_guard','remove_complete_consumption','duplicate_trust']},'prefilter_malformed_key':d}
for name,candidate in candidates.items():
 for optimized in ([False,True] if name=='healthy' else [False]):
  label=name+('-optimized' if optimized else '');target=out/(label+'.json')
  cmd=[sys.executable,'-B']+(['-O'] if optimized else [])+[str(R/'worker.py'),str(candidate),str(P/'stage1/own-vectors.json'),str(target)]
  run=subprocess.run(cmd,capture_output=True,timeout=60);(out/(label+'.log')).write_bytes(run.stdout+run.stderr)
  if run.returncode:raise RuntimeError(label+' crashed')
  data=json.loads(target.read_bytes());observed=next(x for x in data['rows'] if x['name']==case['name']);positive=next(x for x in data['rows'] if x['name']=='positive')
  summary.append(dict(candidate=label,total=data['total'],matched=data['matched'],case_match=observed['match'],case_reasons=observed['actual']['reasons'],case_actual=observed['actual'],positive_control_match=positive['match'],differences=[x['name'] for x in data['rows'] if not x['match']]))
  print(label,data['matched'],observed['actual']['reasons'],flush=True)
assert all(x['case_match'] for x in summary if x['candidate'] not in ['duplicate_trust','prefilter_malformed_key'])
assert all(not x['case_match'] and x['case_reasons']==[] for x in summary if x['candidate'] in ['duplicate_trust','prefilter_malformed_key'])
assert all(x['positive_control_match'] for x in summary)
historical=json.loads((P/'stage2/mutants/duplicate_trust/results.json').read_bytes())
oldhit=next(x for x in historical['differences'] if x['id']==case['name'])
save('HISTORICAL_MUTATION_REFERENCE.json',dict(file='stage2/mutants/duplicate_trust/results.json',sha256=sha(P/'stage2/mutants/duplicate_trust/results.json'),observation=oldhit))
assert before=={p.relative_to(O).as_posix():sha(p) for p in O.rglob('*') if p.is_file()}
assert published=={p.relative_to(P).as_posix():sha(p) for p in P.rglob('*') if p.is_file() and '.git' not in p.relative_to(P).parts}
save('RESULTS.json',dict(classification='post-disclosure review',already_in_frozen95=True,new_vectors_added_to_cold_corpus=0,observations=summary,original_files_unchanged=len(before),published_files_unchanged=len(published),no_push=True))
