"""Independent synthetic producer. Deterministic PUBLIC TEST seeds only; no real keys."""
import copy,json
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
from codec import encode,decode,Map,Tag
from verifier import digest,H,ABP
ROOT=Path(__file__).resolve().parent
def plain(x):
 if isinstance(x,Map):return {plain(k):plain(v) for k,v in x.pairs}
 if isinstance(x,list):return [plain(v) for v in x]
 return x
def pack(x):
 if type(x) is bytes:return {'$bytes':x.hex()}
 if type(x) is dict:return {'$map':[[pack(k),pack(v)] for k,v in x.items()]}
 if type(x) is list:return [pack(v) for v in x]
 return x
def unpack(x):
 if type(x) is dict:
  if '$bytes' in x:return bytes.fromhex(x['$bytes'])
  if '$map' in x:return {unpack(k):unpack(v) for k,v in x['$map']}
 if type(x) is list:return [unpack(v) for v in x]
 return x
KEYS={name:Ed25519PrivateKey.from_private_bytes(digest(('CBAP cold public test seed '+name).encode())) for name in ['issuer','forum','executor','executor2']}
ATP=digest(b'opaque local policy identifier - test only')
def sign(payload,key):
 kid=payload[{1:6,2:9,3:4,4:10,5:10}[payload[2]]].encode();protected=encode({1:-19,4:kid});body=encode(payload)
 return encode(Tag(18,[protected,{},body,KEYS[key].sign(encode(['Signature1',protected,b'',body]))]))
def fixture(hooks=None):
 hooks=hooks or {};action=hooks.get('action_bytes',b'local synthetic action; no execution');policies=[('https://pol.example/'+str(i),('opaque policy '+str(i)).encode()) for i in range(5)]
 refs=[[u,digest(b)] for u,b in policies];nonce=b'N'*16
 t={1:b'A'*16,2:ABP,3:ATP,4:'issuer',5:[100,200],6:digest(action),7:['https://forum.example/','https://forum.example/submit','forum'],8:refs[0],9:refs[1],10:[1,30],11:[0],12:refs[2],13:[[3,'https://access.example/',300]],14:90,15:300,16:nonce}
 def change(name,obj):
  if name in hooks:hooks[name](obj)
 change('terms',t)
 a={1:1,2:2,3:H('agent-contestation-forum-terms-v1',[t[i] for i in range(1,11)]),4:90,5:300,6:refs[3],7:refs[4],8:90,9:'forum'};change('acceptance',a);sa=sign(a,'forum')
 c={1:1,2:1,3:t,4:[0,digest(sa)],5:[],6:'issuer'};change('cpo',c);sc=sign(c,'issuer')
 au={1:1,2:3,3:t[1],4:'issuer',5:'synthetic-agent',6:t[6],7:t[5][0],8:t[5][1],9:digest(sc),10:nonce};change('authorization',au);sau=sign(au,'issuer')
 ev={1:1,2:4,3:digest(sau),4:t[1],5:t[6],6:digest(sc),7:1,8:110,9:nonce,10:'executor'};change('verification',ev);sev=sign(ev,'executor2' if ev[10]=='executor2' else 'executor')
 ex={1:1,2:5,3:digest(sau),4:digest(sev),5:t[1],6:t[6],7:1,8:120,9:nonce,10:'executor'};change('execution',ex);sex=sign(ex,'executor2' if ex[10]=='executor2' else 'executor')
 b={1:1,2:sc,3:sa,4:sau,5:sev,6:sex,7:action,8:sorted([[digest(x),x] for u,x in policies])};change('bundle',b)
 trust=[]
 for name,key in KEYS.items():
  entry={'role':'issuer-role' if name=='issuer' else 'forum-role' if name=='forum' else 'executor-role','entry-kid':name.encode(),'key-value':{1:1,-1:6,-2:key.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw)}}
  if name=='forum':entry['forum-id-authorization']='https://forum.example/'
  trust.append(entry)
 return dict(raw=encode(b),verification_time=125,expected_atp=ATP,trust=trust)
def expected(boundary=None,changes=None,window='open'):
 names='binding pre_execution_evidence discoverability forum_acknowledgement forum_operational_status selection_provenance access_binding notice_evidence retrievability filing_window_status policy_freshness declared_effect effect_acceptance effect_trigger effect_ordering effect_application'.split()
 r={x:'indeterminate' for x in names};r.update(forum_operational_status='not_checked',retrievability='not_checked',reasons=[])
 end=boundary if boundary else 23
 if end>4:r['notice_evidence']='not_claimed'
 if end>6:r.update(declared_effect='none',effect_acceptance='not_required',effect_trigger='not_applicable',effect_ordering='not_applicable',effect_application='not_applicable')
 if end>14:r['discoverability']='complete'
 if end>15:r.update(binding='valid',selection_provenance='unilateral')
 if end>20:r['pre_execution_evidence']='executor_attested'
 if end>22:r.update(forum_acknowledgement='valid_exact',access_binding='valid',filing_window_status=window)
 reasons='verification_time_invalid local_input_invalid outer_encoding_invalid bundle_schema_invalid policy_set_invalid cpo_invalid forum_acceptance_invalid authorization_invalid executor_verification_invalid execution_record_invalid cpo_binding_mismatch acceptance_binding_mismatch action_digest_mismatch profile_binding_mismatch authorization_projection_mismatch forum_terms_mismatch authorization_digest_mismatch executor_verification_mismatch execution_record_mismatch executor_ordering_invalid filing_deadline_overflow filing_horizon_invalid'.split()
 if boundary:r['reasons']=[reasons[boundary-1]]
 r.update(changes or {});return r
def generate():
 out=[]
 def case(name,b=None,changes=None,hooks=None,edit=None,window='open'):
  f=fixture(hooks)
  if edit:edit(f)
  out.append(dict(name=name,input=pack(f),expected=expected(b,changes,window)))
 case('positive');case('not-open',edit=lambda f:f.update(verification_time=119),window='not_open')
 case('deadline-open',edit=lambda f:f.update(verification_time=149));case('deadline-closed',edit=lambda f:f.update(verification_time=150),window='closed')
 case('different-executors',hooks={'execution':lambda x:x.update({10:'executor2'})})
 case('different-nonces',hooks={'execution':lambda x:x.update({9:b'Z'*16})})
 case('unknown-local-role',edit=lambda f:f['trust'].append({'role':'unknown','entry-kid':b'', 'key-value':None}))
 for value in [True,False,None,'5',-1,2**64,1.5]:case('bad-time-'+repr(value),1,edit=lambda f,v=value:f.update(verification_time=v,raw=b'bad',trust=None))
 case('bad-atp',2,edit=lambda f:f.update(expected_atp=b'x',raw=b'bad'))
 case('local-null-key-present',6,edit=lambda f:f['trust'][0].update({'key-value':None}))
 case('empty-trust',6,edit=lambda f:f.update(trust=[]))
 case('duplicate-malformed-key-entry',6,edit=lambda f:f['trust'].append(dict(f['trust'][0],**{'key-value':None})))
 case('nonforum-auth-member',2,edit=lambda f:f['trust'][0].update({'forum-id-authorization':'https://forum.example/'}))
 case('outer-trailing',3,edit=lambda f:f.update(raw=f['raw']+b'\x00'))
 case('outer-simple-valid-schema-invalid',4,edit=lambda f:f.update(raw=b'\xf5'))
 case('outer-array-key',4,edit=lambda f:f.update(raw=encode(Map([([],1)]))))
 case('nonshortest',3,edit=lambda f:f.update(raw=b'\x18\x01'))
 case('duplicate-keys',3,edit=lambda f:f.update(raw=bytes.fromhex('a201010102')))
 case('truncated-length',3,edit=lambda f:f.update(raw=bytes.fromhex('5bffffffffffffffff')))
 case('unknown-member',4,hooks={'bundle':lambda x:x.update({9:0})})
 case('empty-policy',4,hooks={'bundle':lambda x:x.update({8:[]})})
 case('policy-unsorted',5,hooks={'bundle':lambda x:x[8].reverse()})
 case('policy-integrity',5,hooks={'bundle':lambda x:x[8][0].__setitem__(1,b'wrong')})
 def corrupt(f,index):
  b=plain(decode(f['raw']));v=decode(b[index],True).value;v[3]=bytes([v[3][0]^1])+v[3][1:];b[index]=encode(Tag(18,v));f['raw']=encode(b)
 for index,changes in [(2,dict(binding='invalid',access_binding='invalid')),(3,dict(forum_acknowledgement='invalid')),(4,dict(binding='invalid')),(5,dict(pre_execution_evidence='invalid')),(6,dict(pre_execution_evidence='invalid'))]:
  case('bad-signature-'+str(index),index+4,changes,edit=lambda f,i=index:corrupt(f,i))
 case('effect-vocabulary',6,hooks={'terms':lambda x:x.update({11:[1]})})
 case('cpo-digest',11,dict(binding='invalid'),hooks={'authorization':lambda x:x.update({9:b'X'*32})})
 case('acceptance-digest',12,dict(forum_acknowledgement='invalid'),hooks={'cpo':lambda x:x.update({4:[0,b'X'*32]})})
 case('action-bytes',13,dict(binding='invalid'),hooks={'bundle':lambda x:x.update({7:b'changed'})})
 case('ev-action',13,dict(pre_execution_evidence='invalid'),hooks={'verification':lambda x:x.update({5:b'X'*32})})
 case('abp',14,hooks={'terms':lambda x:x.update({2:b'X'*32})})
 case('opaque-atp',14,edit=lambda f:f.update(expected_atp=b'X'*32))
 case('issuer-term',14,dict(binding='invalid',access_binding='invalid'),hooks={'terms':lambda x:x.update({4:'other'})})
 case('zero-duration',14,hooks={'terms':lambda x:x.update({10:[1,0]})})
 case('missing-policy',14,dict(discoverability='incomplete'),hooks={'bundle':lambda x:x[8].pop()})
 case('auth-projection',15,dict(binding='invalid'),hooks={'authorization':lambda x:x.update({3:b'B'*16})})
 case('forum-projection',16,dict(forum_acknowledgement='invalid_scope'),hooks={'acceptance':lambda x:x.update({3:b'X'*32})})
 case('forum-no-authorization',16,dict(forum_acknowledgement='invalid'),edit=lambda f:f['trust'][1].pop('forum-id-authorization'))
 case('forum-wildcard',16,dict(forum_acknowledgement='invalid'),edit=lambda f:f['trust'][1].update({'forum-id-authorization':'*'}))
 case('authorization-digest',17,dict(pre_execution_evidence='invalid'),hooks={'verification':lambda x:x.update({3:b'X'*32})})
 case('ev-cpo-binding',18,dict(pre_execution_evidence='invalid'),hooks={'verification':lambda x:x.update({6:b'X'*32})})
 case('execution-binding',19,dict(pre_execution_evidence='invalid'),hooks={'execution':lambda x:x.update({4:b'X'*32})})
 case('time-order',20,dict(pre_execution_evidence='invalid'),hooks={'execution':lambda x:x.update({8:109})})
 case('deadline-overflow',21,hooks={'terms':lambda x:x.update({10:[1,2**64-1]})})
 case('forum-horizon',22,dict(forum_acknowledgement='invalid_scope'),hooks={'acceptance':lambda x:x.update({5:149})})
 case('cpo-horizon',22,hooks={'terms':lambda x:x.update({15:149})})
 case('access-horizon',22,dict(access_binding='invalid'),hooks={'terms':lambda x:x[13][0].__setitem__(2,149)})
 positives=['https://forum.example','https://forum.example:1/','https://forum.example:443/cases?open=1','https://forum.example:65535/','https://[2001:db8::1]/cases','https://[v1.a]/cases','https://forum.example/%2Fcase']
 negatives=['HTTPS://forum.example/','https://','https://user@forum.example/','https://forum.example:/','https://forum.example:0/','https://forum.example:00/','https://forum.example:0443/','https://forum.example:00001/','https://forum.example:65536/','https://forum.example/%2/','https://forum.example/#part','https://[:::]/','https://[v1.]/','https://[fe80::1%25eth0]/','https://forum.example/a[b]','https://forum.example/?a=[b]']
 for i,u in enumerate(positives+negatives):case('uri-'+str(i),None if i<len(positives) else 14,hooks={'terms':lambda t,u=u:t[7].__setitem__(1,u)})
 for n,boundary in [(4096,None),(4097,8)]:case('utf8-limit-'+str(n),boundary,dict(binding='invalid') if boundary else None,hooks={'authorization':lambda x,n=n:x.update({5:'a'*n})})
 case('IPvFuture-uppercase-V',hooks={'terms':lambda t:t[7].__setitem__(1,'https://[V1.a]/')})
 case('empty-action',hooks={'action_bytes':b''})
 case('duplicate-key-metadata-ignored',edit=lambda f:f['trust'][0]['key-value'].update({2:b'ignored',4:['ignored']}))
 def envelope(f,func):
  b=plain(decode(f['raw']));v=decode(b[2],True).value;func(v);b[2]=encode(Tag(18,v));f['raw']=encode(b)
 case('cpo-protected-trailing',6,edit=lambda f:envelope(f,lambda v:v.__setitem__(0,v[0]+b'\x00')))
 case('cpo-payload-trailing',6,edit=lambda f:envelope(f,lambda v:v.__setitem__(2,v[2]+b'\x00')))
 case('deprecated-alg',6,edit=lambda f:envelope(f,lambda v:v.__setitem__(0,encode({1:-8,4:b'issuer'}))))
 case('wrong-protected-kid',6,edit=lambda f:envelope(f,lambda v:v.__setitem__(0,encode({1:-19,4:b'other'}))))
 case('short-signature-before-trust',6,edit=lambda f:envelope(f,lambda v:v.__setitem__(3,b'bad')))
 from edwards import L,P
 case('S-equals-L',6,dict(binding='invalid',access_binding='invalid'),edit=lambda f:envelope(f,lambda v:v.__setitem__(3,v[3][:32]+L.to_bytes(32,'little'))))
 case('R-identity',6,dict(binding='invalid',access_binding='invalid'),edit=lambda f:envelope(f,lambda v:v.__setitem__(3,b'\x01'+b'\x00'*31+v[3][32:])))
 case('R-noncanonical',6,dict(binding='invalid',access_binding='invalid'),edit=lambda f:envelope(f,lambda v:v.__setitem__(3,P.to_bytes(32,'little')+v[3][32:])))
 case('same-key-all-roles-placeholder')
 old=KEYS.copy()
 try:
  for k in KEYS:KEYS[k]=old['issuer']
  out[-1]['input']=pack(fixture())
 finally:KEYS.update(old)
 # Key point and scalar faults remain signature failures, not malformed trust.
 for value in [(2**255-19).to_bytes(32,'little'),b'\x01'+b'\x00'*31]:
  case('bad-key-point-'+value.hex()[:8],6,dict(binding='invalid',access_binding='invalid'),edit=lambda f,v=value:f['trust'][0]['key-value'].update({-2:v}))
 return out
if __name__=='__main__':
 rows=generate();(ROOT/'own-vectors.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8',newline='\n');print(len(rows))
