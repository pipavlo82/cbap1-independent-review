"""Corpus transport adapter only; frozen verifier stays unchanged."""
import sys,json,hashlib,time
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'stage1'))
from verifier import verify
from codec import Map
MISSING=object()
def represent(x):
 k=x['kind']
 if k=='bstr':return bytes.fromhex(x['hex'])
 if k=='tstr':return x['text']
 if k=='integer':return int(x['decimal'])
 if k=='bool':return x['value']
 if k=='null':return None
 if k=='sequence':return [represent(y) for y in x['items']]
 if k=='map':
  pairs=[(represent(p['key']),represent(p['value'])) for p in x['entries']]
  # Preserve nonhashable keys and Python bool/int collisions as explicit pairs.
  try:
   d=dict(pairs)
   return d if len(d)==len(pairs) else Map(pairs)
  except TypeError:return Map(pairs)
 raise ValueError('unrecognized corpus transport kind '+k)
def cases():
 for p in sorted((S/'upstream/manifests').glob('*.json')):
  m=json.loads(p.read_bytes());artifact=(p.parent/m['artifact']).resolve();context=(p.parent/m['verification_context']).resolve()
  assert hashlib.sha256(artifact.read_bytes()).hexdigest()==m['sha256']
  assert hashlib.sha256(context.read_bytes()).hexdigest()==m['verification_context_sha256']
  assert m['authority_sha256']==hashlib.sha256((R/'stage1/source/draft-pinto-cbap-1-01.txt').read_bytes()).hexdigest()
  c=json.loads(context.read_bytes());values={k:represent(v) for k,v in c.items()}
  yield m,dict(raw=artifact.read_bytes(),verification_time=values.get('verification_time',MISSING),expected_atp=values.get('authorization_trust_profile_id',MISSING),trust=values.get('trust_set',MISSING))
def main():
 start=time.perf_counter();rows=[]
 for m,inputs in cases():
  try:actual=verify(**inputs);error=None
  except Exception as e:actual=None;error=repr(e)
  rows.append(dict(id=m['vector_id'],surface=m.get('target_surface'),expected=m['expected_result'],actual=actual,error=error,match=actual==m['expected_result']))
 result=dict(total=len(rows),matched=sum(x['match'] for x in rows),seconds=time.perf_counter()-start,rows=rows)
 dest=Path(sys.argv[1]) if len(sys.argv)>1 else S/'differential-initial.json';dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
 print(result['matched'],result['total'])
 for r in rows:
  if not r['match']:print(r['id'],r['error'],r['actual'])
 return result
if __name__=='__main__':main()
