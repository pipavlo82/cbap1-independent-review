import sys,subprocess,hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=R/'stage2';root=S/'mutants';root.mkdir(exist_ok=True)
changes=[
 ('skip_signature','verifier.py',"need(edwards.verify(keyget(k,-2),v[3],encode(['Signature1',v[0],b'',v[2]])),b)","need(True,b)"),
 ('ignore_role','verifier.py',"e['role']==role and e['entry-kid']==protected[4]","e['entry-kid']==protected[4]"),
 ('duplicate_trust','verifier.py','len(matches)==1','len(matches)>=1'),
 ('ignore_atp','verifier.py','need(t[3]==expected_atp,14)','need(True,14)'),
 ('skip_cpo_binding','verifier.py',"need(auth[9]==ch,11,binding='invalid')","need(True,11)"),
 ('skip_forum_scope','verifier.py',"need(forum_entry.get('forum-id-authorization')==t[7][0],16,forum_acknowledgement='invalid')","need(True,16)"),
 ('skip_forum_projection','verifier.py',"need(a[3]==H('agent-contestation-forum-terms-v1',[t[i] for i in range(1,11)]),16,forum_acknowledgement='invalid_scope')","need(True,16)"),
 ('skip_auth_binding','verifier.py',"need(ev[3]==au and ex[3]==au,17,pre_execution_evidence='invalid')","need(True,17)"),
 ('skip_time_order','verifier.py',"need(t[5][0]<=ev[8]<=ex[8]<=t[5][1],20,pre_execution_evidence='invalid')","need(True,20)"),
 ('skip_overflow','verifier.py','need(deadline<=MAX,21)','need(True,21)'),
 ('closed_deadline','verifier.py','verification_time<deadline','verification_time<=deadline'),
 ('skip_access_horizon','verifier.py',"need(any(x[2]>=deadline for x in t[13]),22,access_binding='invalid')","need(True,22)"),
 ('key_independence_invented','verifier.py',"b=kind+5;p=1","b=kind+5;p=1\n if kind==5 and len({keyget(e['key-value'],-2) for e in trust if e['role']=='executor-role'})<2:raise Failure(b)"),
 ('remove_A_subgroup','edwards.py','if equal(a,IDENTITY) or not equal(mul(L,a),IDENTITY):return False','if False:return False'),
 ('remove_R_subgroup','edwards.py','if equal(r,IDENTITY) or not equal(mul(L,r),IDENTITY):return False','if False:return False'),
 ('remove_R_prime_only','edwards.py','if equal(r,IDENTITY) or not equal(mul(L,r),IDENTITY):return False','if equal(r,IDENTITY):return False'),
 ('map_order_primary_guard','codec.py',"if last is not None and kb<=last:raise Invalid('map order or duplicate')","if False:raise Invalid('map order or duplicate')"),
 ('remove_complete_consumption','codec.py',"if pos!=len(raw):raise Invalid('trailing')","if False:raise Invalid('trailing')"),
 ('bool_as_integer','verifier.py','type(x) is int and 0<=x<=MAX','isinstance(x,int) and 0<=x<=MAX'),
]
results=[]
for name,file,old,new in changes:
 d=root/name;d.mkdir(exist_ok=True)
 for p in ['verifier.py','codec.py','edwards.py']:shutil.copy2(R/'stage1'/p,d/p)
 p=d/file;src=p.read_text();assert src.count(old)==1,(name,src.count(old));p.write_text(src.replace(old,new),encoding='utf-8',newline='\n')
 proc=subprocess.run([sys.executable,'-B',str(S/'mutation_worker.py'),str(d)],capture_output=True,timeout=60)
 (d/'run.log').write_bytes(proc.stdout+proc.stderr)
 observed=json.loads((d/'results.json').read_bytes()) if (d/'results.json').exists() else None
 differences=observed['differences'] if observed else []
 status='CRASHED' if proc.returncode or any(x['error'] for x in differences) else 'KILLED' if differences else 'SURVIVED'
 results.append(dict(name=name,file=file,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),exit=proc.returncode,status=status,differences=len(differences),false_positive=sum(x['actual'] is not None and not x['actual']['reasons'] and bool(x['expected']['reasons']) for x in differences)))
 print(name,status,len(differences),flush=True)
(S/'mutation-results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8',newline='\n')
