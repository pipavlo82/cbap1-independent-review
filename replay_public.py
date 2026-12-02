"""Offline replay; writes only replay_output, never the frozen evidence."""
import hashlib,json,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,message):
 if not ok:raise RuntimeError(message)
def main():
 manifest=json.loads((R/'PUBLIC_MANIFEST.json').read_bytes())
 for n,h in manifest.items():require((R/n).is_file() and sha(R/n)==h,'Payload mismatch: '+n)
 seal=json.loads((R/'STAGE1_SEAL.json').read_bytes())
 omitted=json.loads((R/'audit/PUBLIC_EXCLUSIONS.json').read_bytes())
 require(len(omitted)==1 and omitted[0]['file']=='stage1/source/acquisition.json','Unexpected exclusions')
 require(omitted[0]['sha256']==seal['files']['source/acquisition.json'],'Exclusion digest mismatch')
 for n,h in seal['files'].items():
  if n=='source/acquisition.json':
   require(not (R/'stage1'/n).exists(),'Private header file must not be published');continue
  require(sha(R/'stage1'/n)==h,'Sealed file changed: '+n)
 out=R/'replay_output';out.mkdir(exist_ok=True);rows=[]
 def run(label,args,check):
  target=out/(label+'.json')
  # Remove only this runner's prior output to prevent accepting a stale result.
  if target.exists():target.unlink()
  p=subprocess.run([sys.executable,'-B']+args+[str(target)],cwd=R,capture_output=True,timeout=120)
  (out/(label+'.log')).write_bytes(p.stdout+p.stderr)
  data=json.loads(target.read_bytes()) if target.exists() else None
  ok=p.returncode==0 and data is not None and check(data)
  rows.append(dict(name=label,exit=p.returncode,ok=ok));print(label,ok,flush=True)
  require(ok,'Replay failed: '+label)
 for optimized in [False,True]:
  flags=['-O'] if optimized else []
  suffix='optimized' if optimized else 'normal'
  run('own-'+suffix,flags+[str(R/'stage1/run_tests.py')],lambda d:d['passed']==d['total']==95 and all(d['controls'].values()))
  run('author-'+suffix,flags+[str(R/'stage2/differential.py')],lambda d:d['matched']==d['total']==185 and all(x['match'] for x in d['rows']))
 counts={'healthy':70,'remove_R_prime_only':70,'map_order_primary_guard':70,'remove_complete_consumption':70,'ordering_and_reencode_removed':46,'trailing_and_reencode_removed':69,'remove_A_subgroup':68,'remove_R_subgroup':69}
 for name,passed in counts.items():
  source=R/'stage1' if name=='healthy' else R/'stage2/mutants'/name
  run('audit-'+name,[str(R/'audit/probe_worker.py'),str(source)],lambda d,n=passed:d['tests']==70 and d['passed']==n)
 # Source hashes must remain exact after replay too.
 for n,h in manifest.items():require(sha(R/n)==h,'Replay changed payload: '+n)
 (out/'SUMMARY.json').write_text(json.dumps(dict(payload_files=len(manifest),public_seal_verified=18,private_sealed_exclusion=1,checks=rows,passed=True),indent=2)+'\n',encoding='utf-8',newline='\n')
 print('PASS: payload intact; all expected observations reproduced.')
if __name__=='__main__':main()
