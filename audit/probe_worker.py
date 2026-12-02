"""New post-exposure audit probes, not retroactive cold vectors."""
import sys,json,hashlib,copy,itertools
from pathlib import Path
R=Path(__file__).resolve().parents[1];candidate=Path(sys.argv[1]);sys.path.insert(0,str(candidate))
import codec,verifier,edwards
def unpack(x):
 if type(x) is dict:
  if '$bytes' in x:return bytes.fromhex(x['$bytes'])
  if '$map' in x:return {unpack(k):unpack(v) for k,v in x['$map']}
 if type(x) is list:return [unpack(v) for v in x]
 return x
baseline=json.loads((R/'stage1/own-vectors.json').read_bytes())[0];f=unpack(baseline['input']);rows=[]
def record(name,ok,**details):rows.append(dict(id=name,pass_test=bool(ok),**details))
def dec(name,raw,expected,signed=False):
 try:codec.decode(raw,signed);accepted=True;error=None
 except codec.Invalid:accepted=False;error=None
 except Exception as e:accepted=None;error=type(e).__name__
 record(name,accepted==expected,accepted=accepted,expected=expected,error=error,sha256=hashlib.sha256(raw).hexdigest())
for name,b,good in [('integer-short',b'\x17',True),('integer-long',b'\x18\x17',False),('bstr-long-length',b'\x58\x00',False),('tstr-long-length',b'\x78\x00',False),('array64',b'\x98\x40'+b'\x00'*64,True),('array65',b'\x98\x41'+b'\x00'*65,False),('indefinite-array',b'\x9f\xff',False),('indefinite-map',b'\xbf\xff',False),('false',b'\xf4',True),('null',b'\xf6',True),('float',bytes.fromhex('f90000'),False),('undefined',b'\xf7',False),('bad-UTF8',b'\x62\xc0\xaf',False),('outer-tag',b'\xd2\x80',False),('max-bstr',bytes.fromhex('5a00100000')+b'x'*1048576,True),('over-bstr',bytes.fromhex('5a00100001')+b'x'*1048577,False),('max-utf8-bytes',bytes.fromhex('791000')+b'\xc3\xa9'*2048,True),('over-utf8-bytes',bytes.fromhex('791002')+b'\xc3\xa9'*2049,False),('huge-array-count',bytes.fromhex('9bffffffffffffffff'),False),('huge-string-length',bytes.fromhex('5bffffffffffffffff'),False),('trailing',b'\x00\x01',False),('duplicate-map',bytes.fromhex('a201000101'),False)]:dec(name,b,good)
for name,b,good in [('tag18',b'\xd2\x80',True),('tag18-long',bytes.fromhex('d81280'),False),('missing-tag',b'\x80',False),('nested-tag',b'\xd2\xd2\x80',False),('wrong-tag',b'\xd1\x80',False)]:dec(name,b,good,True)
for d in (32,33):dec('array-depth-'+str(d),b'\x81'*d+b'\x00',d==32)
for d in (31,32):dec('signed-depth-'+str(d),b'\xd2'+b'\x81'*d+b'\x00',d==31,True)
# Independent manually encoded keys include the normative cross-length discriminator.
keys=[b'\x00',b'\x18\x64',b'\x20',b'\x60']
for i,perm in enumerate(itertools.permutations(keys)):
 raw=b'\xa4'+b''.join(k+b'\x00' for k in perm);dec('key-permutation-'+str(i),raw,list(perm)==sorted(keys))
record('unicode-not-normalized',codec.decode(b'\x62\xc3\xa9')!=codec.decode(b'\x63e\xcc\x81'))
record('bool-distinct-key',len(codec.decode(bytes.fromhex('a20001f401')).pairs)==2)
record('core-map-order',codec.encode({100:-1,-1:100}).hex()=='a2186420201864')
def runlocal(name,change,reason=None):
 x=copy.deepcopy(f);change(x);v=verifier.verify(**x);record(name,v['reasons']==([] if reason is None else [reason]),actual=v)
runlocal('forum-default-port-distinct',lambda x:x['trust'][1].update({'forum-id-authorization':'https://forum.example:443/'}),'forum_terms_mismatch')
runlocal('forum-case-distinct',lambda x:x['trust'][1].update({'forum-id-authorization':'https://FORUM.example/'}),'forum_terms_mismatch')
runlocal('trust-over64-positive',lambda x:x['trust'].extend([{'role':'unrelated','entry-kid':b'', 'key-value':None} for _ in range(100)]))
def lastduplicate(x):
 x['trust'].extend([{'role':'unrelated','entry-kid':b'', 'key-value':None} for _ in range(100)]);x['trust'].append(copy.deepcopy(x['trust'][0]))
runlocal('trust-over64-last-duplicate',lastduplicate,'cpo_invalid')
# Instrument parser entry without changing original source: no read before B1/B2/size gate.
original=verifier.decode;calls=[]
def tripwire(*a,**k):calls.append(1);raise RuntimeError('parser reached')
try:
 verifier.decode=tripwire
 for name,change,reason in [('B1-before-parse',lambda x:x.update(verification_time=True),'verification_time_invalid'),('B2-before-parse',lambda x:x.update(expected_atp=b''),'local_input_invalid'),('bundle-max-before-parse',lambda x:x.update(raw=b'x'*8388609),'outer_encoding_invalid')]:
  x=copy.deepcopy(f);change(x);calls.clear()
  try:result=verifier.verify(**x);ok=result['reasons']==[reason] and not calls
  except Exception:ok=False
  record(name,ok)
finally:verifier.decode=original
for x in json.loads((R/'stage2/extra-vectors.json').read_bytes()):
 result=verifier.verify(**unpack(x['input']));record(x['name'],result==x['expected'],actual=result)
# Already known primitive identity point, order-two point and prime basepoint.
record('prime-basepoint',edwards.equal(edwards.mul(edwards.L,edwards.B),edwards.IDENTITY))
t=edwards.point((edwards.P-1).to_bytes(32,'little'))
record('torsion-order2',edwards.equal(edwards.mul(2,t),edwards.IDENTITY) and not edwards.equal(edwards.mul(edwards.L,t),edwards.IDENTITY))
destination=Path(sys.argv[2]);destination.parent.mkdir(parents=True,exist_ok=True)
destination.write_text(json.dumps(dict(candidate=candidate.relative_to(R).as_posix(),tests=len(rows),passed=sum(x['pass_test'] for x in rows),rows=rows),indent=2)+'\n',encoding='utf-8',newline='\n')
print(candidate.name,len(rows),sum(x['pass_test'] for x in rows))
