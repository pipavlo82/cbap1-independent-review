import sys,json,subprocess,hashlib,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=R/'stage2';sys.path.insert(0,str(R/'stage1'))
import edwards,vectors
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
rows=[]
for i in range(32):
 key=Ed25519PrivateKey.from_private_bytes(hashlib.sha256(('cross-provider-test'+str(i)).encode()).digest());msg=hashlib.sha512(str(i).encode()).digest()*i
 pub=key.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw);sig=key.sign(msg);big=sig[:32]+(int.from_bytes(sig[32:],'little')+edwards.L).to_bytes(32,'little')
 rows.append(dict(i=i,key=pub.hex(),message=msg.hex(),signature=sig.hex(),positive=edwards.verify(pub,sig,msg),changed_message_rejected=not edwards.verify(pub,sig,msg+b'!'),S_plus_L_rejected=not edwards.verify(pub,big,msg)))
(S/'crypto-crosscheck.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8',newline='\n')
changes=[('trailing_and_reencode_removed',"if pos!=len(raw):raise Invalid('trailing')","if False:raise Invalid('trailing')"),('ordering_and_reencode_removed',"if last is not None and kb<=last:raise Invalid('map order or duplicate')","if False:raise Invalid('map order or duplicate')")]
results=[]
for name,old,new in changes:
 d=S/'mutants'/name;d.mkdir(exist_ok=True)
 for f in ['verifier.py','codec.py','edwards.py']:shutil.copy2(R/'stage1'/f,d/f)
 p=d/'codec.py';src=p.read_text().replace(old,new).replace("if encode(value)!=raw:raise Invalid('reencode mismatch')","if False:raise Invalid('reencode mismatch')");p.write_text(src,encoding='utf-8',newline='\n')
 run=subprocess.run([sys.executable,'-B',str(S/'mutation_worker.py'),str(d)],capture_output=True,timeout=60);(d/'run.log').write_bytes(run.stdout+run.stderr)
 observed=json.loads((d/'results.json').read_bytes());results.append(dict(name=name,exit=run.returncode,differences=len(observed['differences']),status='KILLED' if observed['differences'] else 'SURVIVED',sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 print(results[-1],flush=True)
(S/'supplemental-mutations.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8',newline='\n')
assert all(x['positive'] and x['changed_message_rejected'] and x['S_plus_L_rejected'] for x in rows)
