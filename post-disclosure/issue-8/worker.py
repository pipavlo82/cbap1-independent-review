import sys,json,hashlib
from pathlib import Path
candidate=Path(sys.argv[1]);corpus=Path(sys.argv[2]);out=Path(sys.argv[3])
sys.path.insert(0,str(candidate))
from verifier import verify
def unpack(x):
 if type(x) is dict:
  if '$bytes' in x:return bytes.fromhex(x['$bytes'])
  if '$map' in x:return {unpack(k):unpack(v) for k,v in x['$map']}
 if type(x) is list:return [unpack(v) for v in x]
 return x
rows=[]
for i,v in enumerate(json.loads(corpus.read_bytes())):
 try:actual=verify(**unpack(v['input']));error=None
 except Exception as e:actual=None;error=repr(e)
 rows.append(dict(index_zero_based=i,name=v['name'],expected=v['expected'],actual=actual,error=error,match=actual==v['expected']))
result=dict(total=len(rows),matched=sum(r['match'] for r in rows),source_hashes={n:hashlib.sha256((candidate/n).read_bytes()).hexdigest() for n in ['codec.py','edwards.py','verifier.py']},rows=rows)
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
print(out.stem,result['matched'],result['total'])
