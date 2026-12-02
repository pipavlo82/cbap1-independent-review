import sys,json,hashlib,random,time
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'stage1'))
from codec import decode,encode,Invalid,Tag,Map
from verifier import verify,uri
import vectors,edwards
def point_bytes(p):
 z=pow(p[2],edwards.P-2,edwards.P);x=p[0]*z%edwards.P;y=p[1]*z%edwards.P
 return (y|((x&1)<<255)).to_bytes(32,'little')
class Forged:
 def __init__(self,mode,real):self.mode=mode;self.real=real
 def public_key(self):return self
 def public_bytes(self,*a):
  if self.mode=='A-identity':return b'\x01'+b'\x00'*31
  if self.mode=='A-order2':return (edwards.P-1).to_bytes(32,'little')
  return self.real.public_key().public_bytes(*a)
 def sign(self,m):
  if self.mode=='A-identity':return point_bytes(edwards.B)+(1).to_bytes(32,'little')
  if self.mode=='A-order2':
   key=(edwards.P-1).to_bytes(32,'little')
   for s in range(1,1000):
    rb=point_bytes(edwards.mul(s,edwards.B));k=int.from_bytes(hashlib.sha512(rb+key+m).digest(),'little')%edwards.L
    if k%2==0:return rb+s.to_bytes(32,'little')
   raise RuntimeError('search bound')
  from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
  key=self.real.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw);rb=b'\x01'+b'\x00'*31
  seed=hashlib.sha256(b'CBAP cold public test seed issuer').digest();h=bytearray(hashlib.sha512(seed).digest()[:32]);h[0]&=248;h[31]&=63;h[31]|=64;a=int.from_bytes(h,'little')
  k=int.from_bytes(hashlib.sha512(rb+key+m).digest(),'little')%edwards.L
  return rb+((k*a)%edwards.L).to_bytes(32,'little')
def generate():
 cases=[];old=vectors.KEYS['issuer']
 for mode in ['A-identity','A-order2','R-identity-equation-valid']:
  try:
   vectors.KEYS['issuer']=Forged(mode,old);f=vectors.fixture()
   cases.append(dict(name=mode,input=vectors.pack(f),expected=vectors.expected(6,dict(binding='invalid',access_binding='invalid'))))
  finally:vectors.KEYS['issuer']=old
 return cases
def main():
 out=R/'stage2';cases=generate();(out/'extra-vectors.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8',newline='\n');rows=[]
 for c in cases:
  actual=verify(**vectors.unpack(c['input']));rows.append(dict(name=c['name'],actual=actual,match=actual==c['expected']))
 controls=[]
 for depth in [32,33]:
  b=b'\x81'*depth+b'\x00'
  try:decode(b);ok=True
  except Invalid:ok=False
  controls.append(dict(name='depth'+str(depth),accepted=ok,match=ok==(depth==32)))
 for b,good in [(b'\x58\x20'+b'x'*32,True),(b'\x5a\x00\x10\x00\x01',False),(bytes.fromhex('a2186420201864'),True),(bytes.fromhex('a2201864186420'),False),(bytes.fromhex('a20001f401'),True)]:
  try:decode(b);ok=True
  except Invalid:ok=False
  controls.append(dict(name='codec-'+b.hex()[:30],accepted=ok,match=ok==good))
 # Finite hostile byte smoke test: invalid encodings must not escape as Python errors.
 seed=2026120201;rng=random.Random(seed);f=vectors.fixture();errors=[];dig=hashlib.sha256();counts={}
 for i in range(1500):
  raw=bytes(rng.randrange(256) for _ in range(rng.randrange(0,200)));dig.update(len(raw).to_bytes(4,'big')+raw)
  try:
   result=verify(raw,f['verification_time'],f['expected_atp'],f['trust']);reason=tuple(result['reasons']);counts[str(reason)]=counts.get(str(reason),0)+1
  except Exception as e:errors.append(dict(i=i,error=repr(e),hex=raw.hex()))
 result=dict(rows=rows,controls=controls,fuzz_seed=seed,fuzz_cases=1500,fuzz_sha256=dig.hexdigest(),fuzz_exceptions=errors,fuzz_counts=counts)
 (out/'extra-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n');print(result)
if __name__=='__main__':main()
