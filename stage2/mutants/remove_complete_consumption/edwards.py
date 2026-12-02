"""Independent public-data Ed25519 verifier; NOT constant-time secret-key code.
RFC8032 arithmetic, plus CBAP-1 canonical, nonidentity prime-subgroup gates.
"""
import hashlib
P=2**255-19;L=2**252+27742317777372353535851937790883648493
D=(-121665*pow(121666,P-2,P))%P;I=pow(2,(P-1)//4,P)
IDENTITY=(0,1,1,0)
def point(data):
 if type(data) is not bytes or len(data)!=32:raise ValueError('point length')
 n=int.from_bytes(data,'little');sign=n>>255;y=n&((1<<255)-1)
 if y>=P:raise ValueError('y noncanonical')
 xx=(y*y-1)*pow(D*y*y+1,P-2,P)%P;x=pow(xx,(P+3)//8,P)
 if x*x%P!=xx:x=x*I%P
 if x*x%P!=xx or x==0 and sign:raise ValueError('point recovery')
 if x&1!=sign:x=P-x
 return x,y,1,x*y%P
def add(a,b):
 x,y,z,t=a;u,v,w,s=b
 aa=(y-x)*(v-u)%P;bb=(y+x)*(v+u)%P;cc=2*D*t*s%P;dd=2*z*w%P
 e=(bb-aa)%P;f=(dd-cc)%P;g=(dd+cc)%P;h=(bb+aa)%P
 return e*f%P,g*h%P,f*g%P,e*h%P
def mul(n,a):
 r=IDENTITY
 while n:
  if n&1:r=add(r,a)
  a=add(a,a);n>>=1
 return r
def equal(a,b):return (a[0]*b[2]-b[0]*a[2])%P==0 and (a[1]*b[2]-b[1]*a[2])%P==0
B=point(bytes.fromhex('58'+'66'*31))
def verify(key,sig,message):
 try:
  a=point(key);r=point(sig[:32]);s=int.from_bytes(sig[32:],'little')
  if len(sig)!=64 or s>=L:return False
  if equal(a,IDENTITY) or not equal(mul(L,a),IDENTITY):return False
  if equal(r,IDENTITY) or not equal(mul(L,r),IDENTITY):return False
  k=int.from_bytes(hashlib.sha512(sig[:32]+key+message).digest(),'little')%L
  return equal(mul(s,B),add(r,mul(k,a)))
 except ValueError:return False
