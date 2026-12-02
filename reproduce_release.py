"""Reproduce release evidence without modifying any frozen artifact."""
import hashlib,json,subprocess,sys,shutil,zipfile,tempfile
from pathlib import Path
R=Path(__file__).resolve().parent; O=R/'replay_output';O.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(ok,msg):
 if not ok:raise RuntimeError(msg)
def inventory():
 m=json.loads((R/'RELEASE_MANIFEST.json').read_bytes())
 for n,h in m.items():need(sha(R/n)==h,'Release digest: '+n)
 return m
def call(args,label):
 p=subprocess.run([sys.executable,'-B']+list(map(str,args)),cwd=R,capture_output=True,timeout=180)
 (O/(label+'.log')).write_bytes(p.stdout+p.stderr)
 need(p.returncode==0,'Failed '+label);print(label,'PASS',flush=True)
manifest=inventory()
call([R/'replay_public.py'],'frozen-replay')
campaign=json.loads((R/'stage2/mutation-results.json').read_bytes())+json.loads((R/'stage2/supplemental-mutations.json').read_bytes())
mutations=[]
for row in campaign:
 name=row['name'];target=O/'mutants'/name;target.mkdir(parents=True,exist_ok=True)
 for n in ['verifier.py','codec.py','edwards.py']:shutil.copyfile(R/'stage2/mutants'/name/n,target/n)
 call([R/'stage2/mutation_worker.py',target],'mutation-'+name)
 data=json.loads((target/'results.json').read_bytes());old=json.loads((R/'stage2/mutants'/name/'results.json').read_bytes())
 need(data==old,'Historical mutation result differs: '+name)
 need(not any(x['error'] for x in data['differences']),'Mutation crash: '+name)
 status='KILLED' if data['differences'] else 'SURVIVED'
 need(status==row['status'],'Status differs: '+name)
 mutations.append(dict(name=name,status=status,differences=len(data['differences'])))
need(sum(x['status']=='KILLED' for x in mutations)==18 and len(mutations)==21,'Campaign totals')
follow=R/'post-disclosure/issue-8';issue=[]
for name,source in [('healthy',R/'stage1'),('prefilter',follow/'mutants/prefilter_malformed_key')]+[(n,R/'stage2/mutants'/n) for n in ['duplicate_trust','remove_R_prime_only','map_order_primary_guard','remove_complete_consumption']]:
 target=O/('issue8-'+name+'.json')
 call([follow/'worker.py',source,R/'stage1/own-vectors.json',target],'issue8-'+name)
 data=json.loads(target.read_bytes());case=next(x for x in data['rows'] if x['name']=='duplicate-malformed-key-entry')
 bad=name in ['prefilter','duplicate_trust']
 need(data['matched']==(94 if bad else 95) and case['actual']['reasons']==([] if bad else ['cpo_invalid']),'Issue8 mismatch '+name)
 issue.append(dict(candidate=name,matched=data['matched'],reason=case['actual']['reasons']))
# Check every separately retained evidence ZIP against its own checksum and internal manifest.
for directory,filename in [(R/'package','cbap1-independent-review-evidence.zip'),(follow,'cbap1-issue8-post-disclosure-evidence.zip')]:
 expected=(directory/'SHA256SUMS.txt').read_text(encoding='utf-8').split()[0]
 need(sha(directory/filename)==expected,'Archive digest '+filename)
 with zipfile.ZipFile(directory/filename) as z:
  mn='PUBLIC_MANIFEST.json' if directory.name=='package' else 'MANIFEST.json'
  for n,h in json.loads(z.read(mn)).items():need(hashlib.sha256(z.read(n)).hexdigest()==h,'Archive payload '+n)
inventory()
(O/'RELEASE_RESULTS.json').write_text(json.dumps(dict(status='PASS_SCOPED_REPRODUCTION',manifest_files=len(manifest),frozen_replay=json.loads((O/'SUMMARY.json').read_bytes()),mutations=mutations,issue8=issue,security_certification=False),indent=2)+'\n',encoding='utf-8',newline='\n')
print('PASS: 95 own / 185 author; 18 killed / 3 surviving; issue8; all hashes intact',flush=True)
