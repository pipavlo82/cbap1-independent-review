"""Verify frozen V3 archive, then replay in disposable storage. No historical writes."""
import hashlib,json,subprocess,sys,tempfile,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
def require(ok,message):
 if not ok:raise ValueError(message)
def read(p):return json.loads(p.read_bytes())
for line in (HERE/'SHA256SUMS').read_text().splitlines():
 digest,name=line.split('  ',1);require(hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,'publication hash '+name)
archive=HERE/'CBAP1_V3_EVIDENCE.zip'
require(hashlib.sha256(archive.read_bytes()).hexdigest()=='3e52cc1e287315126859d8564cd6ca9f86a1fab84ae1281e7fbf32afaeba9cea','original archive')
quick='--quick' in sys.argv
with tempfile.TemporaryDirectory(prefix='cbap-v3-public-') as tmp:
 root=Path(tmp)
 with zipfile.ZipFile(archive) as z:z.extractall(root)
 subprocess.run([sys.executable,str(root/'verify_manifest.py')],check=True)
 original=read(root/'results/normal.json');controls=read(root/'results/controls-normal.json');mutations=read(root/'MUTATION_RESULTS.json')
 modes=[('normal',[])] if quick else [('normal',[]),('repeat',[]),('optimized',['-O']),('isolated',['-I']),('isolated-optimized',['-I','-O'])]
 for label,flags in modes:
  output='publication-'+label+'.json'
  subprocess.run([sys.executable,*flags,str(root/'reproduce.py'),output],check=True)
  require(read(root/'results'/output)==original,'corpus replay '+label)
  output='publication-controls-'+label+'.json'
  subprocess.run([sys.executable,*flags,str(root/'replay_controls.py'),output],check=True)
  require(read(root/'results'/output)==controls,'control replay '+label)
 if not quick:
  subprocess.run([sys.executable,str(root/'mutation_campaign.py')],check=True)
  require(read(root/'MUTATION_RESULTS.json')==mutations,'mutation classifications and source hashes')
 print(json.dumps(dict(result='PASS',archive='exact',payloads_verified=2811,corpus='220/220;34/34 new',modes=[x[0] for x in modes],controls='257 structured observations plus13 ordered Ed25519 controls',mutations='NOT_EXECUTED' if quick else 'all27 exact;19 semantic,4 diagnostic,2 trace-only,2 equivalent',scope='corpus agreement and scoped controls, not full normative conformance')))
