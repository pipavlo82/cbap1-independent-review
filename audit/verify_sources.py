import hashlib,json,urllib.request,concurrent.futures,datetime,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];U=R/'stage2/upstream'
PIN='65f3b7eea4be4727ed0c79bb88f56961b9f13b69'
BASE=f'https://raw.githubusercontent.com/CryptoGeekPT/draft-pinto-cbap-1/{PIN}/vectors/cbap1-01-negative-v1/'
def sha(b):return hashlib.sha256(b).hexdigest()
def fetch(name):
 with urllib.request.urlopen(BASE+name,timeout=30) as f:data=f.read()
 return dict(file=name,sha256=sha(data),matches_local=data==(U/name).read_bytes())
def main():
 rows=[];files=[]
 for p in sorted((U/'manifests').glob('*.json')):
  m=json.loads(p.read_bytes());a=(p.parent/m['artifact']).resolve();c=(p.parent/m['verification_context']).resolve()
  assert a.is_relative_to(U.resolve()) and c.is_relative_to(U.resolve())
  assert sha(a.read_bytes())==m['sha256'] and sha(c.read_bytes())==m['verification_context_sha256']
  row=dict(id=m['vector_id'],classification=m['class'],authority=m['authority'],authority_sha256=m['authority_sha256'],artifact=a.relative_to(U).as_posix(),artifact_sha256=sha(a.read_bytes()),context=c.relative_to(U).as_posix(),context_sha256=sha(c.read_bytes()),manifest=p.relative_to(U).as_posix(),manifest_sha256=sha(p.read_bytes()),target=m.get('target_surface'))
  files.extend([row['artifact'],row['context'],row['manifest']]);rows.append(row)
 with concurrent.futures.ThreadPoolExecutor(12) as pool:remote=list(pool.map(fetch,files+['SHA256SUMS']))
 texturl='https://www.ietf.org/archive/id/draft-pinto-cbap-1-01.txt'
 with urllib.request.urlopen(texturl,timeout=30) as f:spec=f.read()
 assert sha(spec)=='abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279'
 assert all(x['matches_local'] for x in remote)
 head=subprocess.run(['git','ls-remote','https://github.com/CryptoGeekPT/draft-pinto-cbap-1.git','refs/heads/main'],capture_output=True,text=True,check=True).stdout.strip()
 out=dict(commit=PIN,observed_main=head,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),spec_sha256=sha(spec),vector_count=len(rows),files_rechecked=len(remote),remote_mismatches=[],vectors=rows,remote=remote)
 (R/'audit/AUTHOR_VECTOR_INDEX.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8',newline='\n');print(len(rows),'vectors,',len(remote),'remote files match')
if __name__=='__main__':main()
