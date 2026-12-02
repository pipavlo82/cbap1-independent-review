"""Independent bounded CBAP-1 Core Deterministic CBOR, no third-party CBOR code."""
from dataclasses import dataclass
class Invalid(ValueError):pass
@dataclass
class Tag:
 number:int
 value:object
@dataclass
class Map:
 pairs:list
 def __len__(self):return len(self.pairs)
 def __getitem__(self,key):
  for k,v in self.pairs:
   if type(k) is type(key) and k==key:return v
  raise KeyError(key)
 def get(self,key,default=None):
  try:return self[key]
  except KeyError:return default
def head(major,n):
 if not 0<=n<2**64:raise Invalid('argument range')
 if n<24:return bytes([major*32+n])
 for size,ai in [(1,24),(2,25),(4,26),(8,27)]:
  if n<1<<(8*size):return bytes([major*32+ai])+n.to_bytes(size,'big')
def encode(x):
 if x is False:return b'\xf4'
 if x is True:return b'\xf5'
 if x is None:return b'\xf6'
 if type(x) is int:return head(0,x) if x>=0 else head(1,-1-x)
 if type(x) is bytes:return head(2,len(x))+x
 if type(x) is str:
  b=x.encode('utf-8');return head(3,len(b))+b
 if type(x) is list:return head(4,len(x))+b''.join(encode(v) for v in x)
 if isinstance(x,Tag):return head(6,x.number)+encode(x.value)
 if isinstance(x,(dict,Map)):
  pairs=x.items() if isinstance(x,dict) else x.pairs
  pairs=sorted((encode(k),encode(v)) for k,v in pairs)
  if any(pairs[i][0]==pairs[i-1][0] for i in range(1,len(pairs))):raise Invalid('duplicate')
  return head(5,len(pairs))+b''.join(k+v for k,v in pairs)
 raise Invalid('unsupported encoder type')
def decode(raw,signed=False):
 if type(raw) is not bytes:raise Invalid('byte input')
 pos=0
 def item(depth=0):
  nonlocal pos
  if depth>32 or pos>=len(raw):raise Invalid('depth or truncation')
  initial=raw[pos];pos+=1;major=initial>>5;ai=initial&31
  if major==7:
   if ai not in (20,21,22):raise Invalid('simple or float')
   return {20:False,21:True,22:None}[ai]
  if ai<24:n=ai
  elif ai in (24,25,26,27):
   size=1<<(ai-24)
   if size>len(raw)-pos:raise Invalid('argument truncated')
   n=int.from_bytes(raw[pos:pos+size],'big');pos+=size
   if n<([24,256,65536,2**32][ai-24]):raise Invalid('nonshortest')
  else:raise Invalid('indefinite/reserved')
  if major==0:return n
  if major==1:return -1-n
  if major in (2,3):
   if n>(1048576 if major==2 else 4096) or n>len(raw)-pos:raise Invalid('string bounds')
   b=raw[pos:pos+n];pos+=n
   if major==2:return b
   try:return b.decode('utf-8','strict')
   except UnicodeError:raise Invalid('UTF8')
  if major in (4,5):
   if n>64 or n*(2 if major==5 else 1)>len(raw)-pos:raise Invalid('collection bounds')
   if major==4:return [item(depth+1) for _ in range(n)]
   pairs=[];last=None
   for _ in range(n):
    start=pos;k=item(depth+1);kb=raw[start:pos]
    if last is not None and kb<=last:raise Invalid('map order or duplicate')
    last=kb;pairs.append((k,item(depth+1)))
   return Map(pairs)
  if major==6:
   if not signed or depth!=0 or n!=18:raise Invalid('tag')
   return Tag(18,item(depth+1))
  raise Invalid('major')
 value=item()
 if pos!=len(raw):raise Invalid('trailing')
 if signed and not isinstance(value,Tag):raise Invalid('missing tag')
 if encode(value)!=raw:raise Invalid('reencode mismatch')
 return value
