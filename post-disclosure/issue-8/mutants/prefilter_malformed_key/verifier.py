"""Cold implementation from draft-pinto-cbap-1-01 only. No execution authority."""
import hashlib,re,ipaddress
from codec import Map,Tag,Invalid,decode,encode
import edwards
MAX=2**64-1
def digest(b):return hashlib.sha256(b).digest()
def H(domain,v):return digest(encode([domain,v]))
ABP=H('cbap1-authorization-binding-profile-v1',1)
REASONS=['verification_time_invalid','local_input_invalid','outer_encoding_invalid','bundle_schema_invalid','policy_set_invalid','cpo_invalid','forum_acceptance_invalid','authorization_invalid','executor_verification_invalid','execution_record_invalid','cpo_binding_mismatch','acceptance_binding_mismatch','action_digest_mismatch','profile_binding_mismatch','authorization_projection_mismatch','forum_terms_mismatch','authorization_digest_mismatch','executor_verification_mismatch','execution_record_mismatch','executor_ordering_invalid','filing_deadline_overflow','filing_horizon_invalid']
FIELDS='binding pre_execution_evidence discoverability forum_acknowledgement forum_operational_status selection_provenance access_binding notice_evidence retrievability filing_window_status policy_freshness declared_effect effect_acceptance effect_trigger effect_ordering effect_application'.split()
def initial():
 r={k:'indeterminate' for k in FIELDS};r.update(forum_operational_status='not_checked',retrievability='not_checked',reasons=[]);return r
def uint(x):return type(x) is int and 0<=x<=MAX
def text(x):
 if type(x) is not str:return False
 try:x.encode('utf-8');return True
 except UnicodeError:return False
def bs(x,n=None):return type(x) is bytes and (n is None or len(x)==n)
def fixed(x,n):return type(x) is int and x==n
def arr(x,n):return type(x) is list and len(x)==n
def cmap(x,labels):return isinstance(x,Map) and len(x)==len(labels) and all(type(k) is int for k,v in x.pairs) and {k for k,v in x.pairs}==set(labels)
def ref(x):return arr(x,2) and text(x[0]) and bs(x[1],32)
def terms(t):
 return cmap(t,range(1,17)) and bs(t[1],16) and bs(t[2],32) and bs(t[3],32) and text(t[4]) and arr(t[5],2) and all(uint(x) for x in t[5]) and bs(t[6],32) and arr(t[7],3) and all(text(x) for x in t[7]) and ref(t[8]) and ref(t[9]) and arr(t[10],2) and fixed(t[10][0],1) and uint(t[10][1]) and arr(t[11],1) and fixed(t[11][0],0) and ref(t[12]) and type(t[13]) is list and len(t[13])>=1 and all(arr(x,3) and fixed(x[0],3) and text(x[1]) and uint(x[2]) for x in t[13]) and uint(t[14]) and uint(t[15]) and bs(t[16],16)
def schema(x,kind):
 n={1:6,2:9,3:10,4:10,5:10}[kind]
 if not cmap(x,range(1,n+1)) or not fixed(x[1],1) or not fixed(x[2],kind):return False
 if kind==1:return terms(x[3]) and arr(x[4],2) and fixed(x[4][0],0) and bs(x[4][1],32) and arr(x[5],0) and text(x[6])
 if kind==2:return bs(x[3],32) and uint(x[4]) and uint(x[5]) and ref(x[6]) and ref(x[7]) and uint(x[8]) and text(x[9])
 if kind==3:return bs(x[3],16) and text(x[4]) and text(x[5]) and bs(x[6],32) and uint(x[7]) and uint(x[8]) and bs(x[9],32) and bs(x[10],16)
 if kind==4:return bs(x[3],32) and bs(x[4],16) and bs(x[5],32) and bs(x[6],32) and fixed(x[7],1) and uint(x[8]) and bs(x[9],16) and text(x[10])
 return bs(x[3],32) and bs(x[4],32) and bs(x[5],16) and bs(x[6],32) and fixed(x[7],1) and uint(x[8]) and bs(x[9],16) and text(x[10])
def uri(s):
 if not text(s) or not s.isascii() or not s.startswith('https://') or '#' in s:return False
 tail=s[8:];authority=re.split(r'[/?]',tail,1)[0];rest=tail[len(authority):]
 if not authority or '@' in authority:return False
 port=None
 unreserved=r'A-Za-z0-9._~\-';sub=r"!$&'()*+,;="
 atom='(?:['+unreserved+sub+']|%[0-9A-Fa-f]{2})'
 if authority.startswith('['):
  end=authority.find(']')
  if end<0:return False
  host=authority[1:end];suffix=authority[end+1:]
  if '%' in host:return False
  if re.fullmatch(r'[vV][0-9A-Fa-f]+\.['+unreserved+sub+r':]+',host) is None:
   try:ipaddress.IPv6Address(host)
   except ValueError:return False
  if suffix:
   if not suffix.startswith(':'):return False
   port=suffix[1:]
 else:
  if authority.count(':')>1:return False
  host,sep,prt=authority.partition(':');port=prt if sep else None
  if not host or re.fullmatch(atom+'+',host) is None:return False
 if port is not None and (re.fullmatch('[1-9][0-9]{0,4}',port) is None or int(port)>65535):return False
 path,sep,query=rest.partition('?');pchar='(?:['+unreserved+sub+':@]|%[0-9A-Fa-f]{2})'
 return re.fullmatch('(?:/'+pchar+'*)*',path) is not None and (not sep or re.fullmatch('(?:'+pchar+'|[/?])*',query) is not None)
class Failure(Exception):
 def __init__(self,b,changes=None):self.b=b;self.changes=changes or {}
def need(ok,b,**changes):
 if not ok:raise Failure(b,changes)
def keyget(k,label,default=None):
 if isinstance(k,Map):return k.get(label,default)
 if type(k) is dict:
  for a,v in k.items():
   if type(a) is int and a==label:return v
 return default
def signed(raw,kind,trust):
 b=kind+5;p=1
 try:
  obj=decode(raw,True);v=obj.value;p=2
  need(arr(v,4) and bs(v[0]) and isinstance(v[1],Map) and len(v[1])==0 and bs(v[2]) and bs(v[3],64),b)
  p=3;protected=decode(v[0]);need(cmap(protected,[1,4]) and fixed(protected[1],-19) and bs(protected[4]) and 1<=len(protected[4])<=64,b)
  p=4;payload=decode(v[2]);p=5;need(schema(payload,kind),b)
  p=6;signer=payload[{1:6,2:9,3:4,4:10,5:10}[kind]];need(protected[4]==signer.encode('utf-8'),b)
  p=7;role={1:'issuer-role',2:'forum-role',3:'issuer-role',4:'executor-role',5:'executor-role'}[kind]
  matches=[e for e in trust if e['role']==role and e['entry-kid']==protected[4] and isinstance(e['key-value'],(dict,Map)) and fixed(keyget(e['key-value'],1),1) and fixed(keyget(e['key-value'],-1),6) and bs(keyget(e['key-value'],-2),32) and fixed(keyget(e['key-value'],3,-19),-19)]
  need(len(matches)==1,b);entry=matches[0];k=entry['key-value']
  need(isinstance(k,(dict,Map)) and fixed(keyget(k,1),1) and fixed(keyget(k,-1),6) and bs(keyget(k,-2),32) and fixed(keyget(k,3,-19),-19),b)
  p=8;need(edwards.verify(keyget(k,-2),v[3],encode(['Signature1',v[0],b'',v[2]])),b)
  return payload,entry
 except (Invalid,Failure):
  changes={}
  if kind==1 and p==8:changes=dict(binding='invalid',access_binding='invalid')
  if kind==2:changes=dict(forum_acknowledgement='invalid')
  if kind==3:changes=dict(binding='invalid')
  if kind in (4,5):changes=dict(pre_execution_evidence='invalid')
  raise Failure(b,changes)
def verify(raw,verification_time,expected_atp,trust):
 result=initial()
 try:
  need(uint(verification_time),1)
  need(bs(expected_atp,32) and type(trust) is list,2)
  for e in trust:
   need(type(e) is dict and set(e)<=set(['role','entry-kid','key-value','forum-id-authorization']),2)
   need(text(e.get('role')) and bs(e.get('entry-kid')) and 'key-value' in e,2)
   need('forum-id-authorization' not in e or e['role']=='forum-role' and text(e['forum-id-authorization']),2)
  need(bs(raw) and len(raw)<=8388608,3)
  try:b=decode(raw)
  except Invalid:raise Failure(3)
  need(cmap(b,range(1,9)) and fixed(b[1],1) and all(bs(b[i]) for i in range(2,8)) and type(b[8]) is list and len(b[8])>=1 and all(arr(p,2) and bs(p[0],32) and bs(p[1]) for p in b[8]),4)
  result['notice_evidence']='not_claimed'
  pairs=b[8];hashes=[p[0] for p in pairs]
  need(len(pairs)<=5 and hashes==sorted(hashes) and len(set(hashes))==len(hashes) and all(digest(p[1])==p[0] for p in pairs),5)
  c,_=signed(b[2],1,trust)
  result.update(declared_effect='none',effect_acceptance='not_required',effect_trigger='not_applicable',effect_ordering='not_applicable',effect_application='not_applicable')
  a,forum_entry=signed(b[3],2,trust);auth,_=signed(b[4],3,trust);ev,_=signed(b[5],4,trust);ex,_=signed(b[6],5,trust);t=c[3]
  ch=digest(b[2]);ah=digest(b[3]);au=digest(b[4]);eh=digest(b[5]);action=digest(b[7])
  need(auth[9]==ch,11,binding='invalid');need(c[4][1]==ah,12,forum_acknowledgement='invalid')
  for value,field in [(t[6],'binding'),(auth[6],'binding'),(ev[5],'pre_execution_evidence'),(ex[6],'pre_execution_evidence')]:need(value==action,13,**{field:'invalid'})
  need(t[2]==ABP,14);need(t[3]==expected_atp,14)
  need(c[6]==t[4],14,binding='invalid',access_binding='invalid')
  need(t[5][0]<=t[5][1],14);need(1<=t[10][1]<=MAX,14)
  for value in [t[7][0],t[7][1],t[8][0],t[9][0],t[12][0]]:need(uri(value),14)
  for access in t[13]:need(uri(access[1]),14,access_binding='invalid')
  for value in [a[6][0],a[7][0]]:need(uri(value),14)
  need(1<=len(t[7][2].encode('utf-8'))<=64,14)
  refs={t[8][1],t[9][1],t[12][1],a[6][1],a[7][1]}
  need(refs<=set(hashes),14,discoverability='incomplete');need(set(hashes)<=refs,14,discoverability='complete')
  result['discoverability']='complete'
  need(auth[3]==t[1] and auth[4]==t[4] and auth[7]==t[5][0] and auth[8]==t[5][1],15,binding='invalid')
  result.update(selection_provenance='unilateral',binding='valid')
  need(a[3]==H('agent-contestation-forum-terms-v1',[t[i] for i in range(1,11)]),16,forum_acknowledgement='invalid_scope')
  need(a[9]==t[7][2],16,forum_acknowledgement='invalid')
  need(forum_entry.get('forum-id-authorization')==t[7][0],16,forum_acknowledgement='invalid')
  need(ev[3]==au and ex[3]==au,17,pre_execution_evidence='invalid')
  need(ev[4]==t[1] and ev[6]==ch,18,pre_execution_evidence='invalid')
  need(ex[4]==eh and ex[5]==t[1],19,pre_execution_evidence='invalid')
  need(t[5][0]<=ev[8]<=ex[8]<=t[5][1],20,pre_execution_evidence='invalid');result['pre_execution_evidence']='executor_attested'
  deadline=ex[8]+t[10][1];need(deadline<=MAX,21)
  need(a[8]<=t[5][0] and a[4]<=t[5][0] and a[5]>=deadline,22,forum_acknowledgement='invalid_scope')
  need(t[14]<=ev[8] and t[15]>=deadline,22)
  need(any(x[2]>=deadline for x in t[13]),22,access_binding='invalid')
  result.update(forum_acknowledgement='valid_exact',access_binding='valid',filing_window_status='not_open' if verification_time<ex[8] else 'open' if verification_time<deadline else 'closed')
 except Failure as failure:result.update(failure.changes);result['reasons']=[REASONS[failure.b-1]]
 return result
