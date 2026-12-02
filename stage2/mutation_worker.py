import sys,json,importlib.util
from pathlib import Path
R=Path(__file__).resolve().parents[1];candidate=Path(sys.argv[1]);sys.path.insert(0,str(candidate))
import verifier
sys.path.append(str(R/'stage1'))
from vectors import unpack
import differential
rows=[]
for source in [R/'stage1/own-vectors.json',R/'stage2/extra-vectors.json']:
 for c in json.loads(source.read_bytes()):
  try:actual=verifier.verify(**unpack(c['input']));error=None
  except Exception as e:actual=None;error=repr(e)
  if actual!=c['expected']:rows.append(dict(source=source.name,id=c['name'],actual=actual,expected=c['expected'],error=error))
for m,inputs in differential.cases():
 try:actual=verifier.verify(**inputs);error=None
 except Exception as e:actual=None;error=repr(e)
 if actual!=m['expected_result']:rows.append(dict(source='author-01',id=m['vector_id'],actual=actual,expected=m['expected_result'],error=error))
(candidate/'results.json').write_text(json.dumps(dict(tested=283,differences=rows),indent=2)+'\n',encoding='utf-8',newline='\n')
print(len(rows),'differences')
