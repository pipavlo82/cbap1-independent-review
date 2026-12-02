import json,sys,time,hashlib,concurrent.futures
from pathlib import Path
from vectors import unpack
from verifier import verify
from codec import encode,decode,Invalid
R=Path(__file__).resolve().parent
def main():
 start=time.perf_counter();rows=[]
 for v in json.loads((R/'own-vectors.json').read_bytes()):
  try:actual=verify(**unpack(v['input']));error=None
  except Exception as e:actual=None;error=repr(e)
  rows.append(dict(name=v['name'],expected=v['expected'],actual=actual,error=error,match=actual==v['expected']))
 controls={'core_lex_order':encode({100:-1,-1:100}).hex()=='a2186420201864'}
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
  v=json.loads((R/'own-vectors.json').read_bytes())[0];results=list(pool.map(lambda _:verify(**unpack(v['input'])),range(12)));controls['concurrent']=all(x==v['expected'] for x in results)
 result=dict(rows=rows,controls=controls,passed=sum(r['match'] for r in rows),total=len(rows),seconds=time.perf_counter()-start)
 dest=Path(sys.argv[1]) if len(sys.argv)>1 else R/'test-results.json';dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
 print(result['passed'],result['total'],controls)
 for r in rows:
  if not r['match']:print(r['name'],r['error'],r['actual'])
 sys.exit(not(all(r['match'] for r in rows) and all(controls.values())))
if __name__=='__main__':main()
