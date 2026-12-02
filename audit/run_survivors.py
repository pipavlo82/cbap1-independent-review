import subprocess,sys,json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];A=R/'audit';out=A/'results';out.mkdir(exist_ok=True)
names=['healthy','remove_R_prime_only','map_order_primary_guard','remove_complete_consumption','ordering_and_reencode_removed','trailing_and_reencode_removed','remove_A_subgroup','remove_R_subgroup']
rows=[]
for name in names:
 d=R/'stage1' if name=='healthy' else R/'stage2/mutants'/name
 target=out/(name+'.json');run=subprocess.run([sys.executable,'-B',str(A/'probe_worker.py'),str(d),str(target)],capture_output=True,timeout=60)
 (out/(name+'.log')).write_bytes(run.stdout+run.stderr)
 r=json.loads(target.read_bytes()) if target.exists() else None
 rows.append(dict(name=name,exit=run.returncode,tests=r['tests'] if r else None,passed=r['passed'] if r else None,failed=[x['id'] for x in r['rows'] if not x['pass_test']] if r else [],source_hashes={n:hashlib.sha256((d/n).read_bytes()).hexdigest() for n in ['codec.py','edwards.py','verifier.py']}));print(rows[-1]['name'],rows[-1]['passed'],flush=True)
(A/'SURVIVOR_REPLAY.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8',newline='\n')
assert rows[0]['passed']==rows[0]['tests']
