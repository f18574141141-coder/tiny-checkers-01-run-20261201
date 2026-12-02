import json,os,sys,urllib.request as u
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4&1) for i in range(32)]
def q(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
N=[];S=[]
for s in range(32):
 r,f=R[s],F[s];a=[];b=[]
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  m=q(r+d,f+e);l=q(r+2*d,f+2*e)
  if m>=0:b+=[(d,m)]
  if m>=0 and l>=0:a+=[(d,m,l)]
 N+=[a];S+=[b]
M=[R[s]*6+max(0,3-abs(F[s]-3)) for s in range(32)]
K=[max(0,3-abs(F[s]-3))+max(0,3-abs(R[s]-3)) for s in range(32)]
def T(P,v,m):
 y=1-2*m
 return [[y*sum(v+P[31-8*j-k] if m else v+P[8*j+k] for k in range(8) if x>>k&1) for x in range(256)] for j in range(4)]
A=T(M,100,0);B=T(K,170,0);C=T(M,100,1);D=T(K,170,1)
G=32000
ND=0;TT={}
class X(Exception):pass
def c(s,a,b,c_,d,e,g,p,t,o):
 n=a|b|c_|d;f=0
 for w,m,l in N[s]:
  if not e and w!=1-2*g:continue
  y=1<<m
  if(c_|d)&y and not(n>>l)&1:
   f=1;h=c_&~y;j=d&~y;v=p+(l,);t2=t|y
   if not e and R[l]==7-7*g:o+=[(v,t2,1)]
   elif not c(l,a,b,h,j,e,g,v,t2,o):o+=[(v,t2,0)]
 return f
def gcap(a,b,c_,d,g):
 if g==0:m,n,o,p=a,b,c_,d
 else:m,n,o,p=c_,d,a,b
 o2=[];x=m|n
 while x:
  y=x&-x;s=y.bit_length()-1;x^=y
  c(s,m&~y,n&~y,o,p,bool(n&y),g,(s,),0,o2)
 return o2
def gen(a,b,c_,d,g):
 w=gcap(a,b,c_,d,g)
 if w:return w
 if g==0:m,n,o,p=a,b,c_,d
 else:m,n,o,p=c_,d,a,b
 r=[];x=m|n
 while x:
  y=x&-x;s=y.bit_length()-1;x^=y
  e=bool(n&y)
  for w,t in S[s]:
   if not e and w!=1-2*g:continue
   if not(m|n|o|p)>>t&1:r+=[((s,t),0,(not e)and R[t]==7-7*g)]
 return r
def ap(a,b,c_,d,g,v):
 p,t2,z=v;f=1<<p[0];h=1<<p[-1]
 if g==1:a,b,c_,d=c_,d,a,b
 m=a&~f;n=b&~f
 if z or b&f:n|=h
 else:m|=h
 return(m,n,c_&~t2,d&~t2)if g==0 else(c_&~t2,d&~t2,m,n)
def ev(a,b,c_,d,g):
 s=0
 for T_,x in((A,a),(B,b),(C,c_),(D,d)):s+=T_[0][x&255]+T_[1][x>>8&255]+T_[2][x>>16&255]+T_[3][x>>24&255]
 return s if g==0 else -s
def qs(a,b,c_,d,g,al,be,pl):
 global ND
 ND+=1
 if ND>G:raise X
 s=ev(a,b,c_,d,g)
 if s>=be:return be
 if s>al:al=s
 if pl>24:return al
 o=gcap(a,b,c_,d,g)
 if not o:return al
 o.sort(key=lambda v:-v[1].bit_count())
 for v in o:
  n=ap(a,b,c_,d,g,v);r=-qs(n[0],n[1],n[2],n[3],1-g,-be,-al,pl+1)
  if r>=be:return be
  if r>al:al=r
 return al
def se(a,b,c_,d,g,dp,al,be,pl):
 global ND
 ND+=1
 if ND>G:raise X
 if dp==0:return qs(a,b,c_,d,g,al,be,pl)
 o=gen(a,b,c_,d,g)
 if not o:return -100000+pl
 k=(a,b,c_,d,g);e=TT.get(k);t=None
 if e and e[0]>=dp:
  t=e[2]
  if e[1]==0:return e[3]
  if e[1]==1 and e[3]<=al:return e[3]
  if e[1]==2 and e[3]>=be:return e[3]
 o.sort(key=lambda v:-(100000*(v is t)+v[1].bit_count()*100+50*v[2]))
 bs=-1000000;a0=al;bv=None
 for v in o:
  n=ap(a,b,c_,d,g,v);r=-se(n[0],n[1],n[2],n[3],1-g,dp-1,-be,-al,pl+1)
  if r>bs:bs=r;bv=v
  if r>al:al=r
  if al>=be:break
 if len(TT)>300000:TT.clear()
 TT[k]=(dp,0 if a0<bs<be else 1 if bs<=a0 else 2,bv,bs)
 return bs
def ch(a,b,c_,d,g):
 global ND
 o=gen(a,b,c_,d,g)
 if len(o)==1:return o[0]
 ND=0;bs=o[0];od=list(o)
 try:
  for dp in range(1,13):
   al=-1000000;bv=None;sc=[]
   for i,v in enumerate(od):
    n=ap(a,b,c_,d,g,v)
    if i==0 or al==-1000000:r=-se(n[0],n[1],n[2],n[3],1-g,dp-1,-1000000,1000000,1)
    else:
     r=-se(n[0],n[1],n[2],n[3],1-g,dp-1,-al-1,-al,1)
     if r>al:r=-se(n[0],n[1],n[2],n[3],1-g,dp-1,-1000000,-al,1)
    sc+=[(r,v)]
    if r>al:al=r;bv=v
   if bv is not None:bs=bv
   sc.sort(reverse=True);od=[v for _,v in sc]
 except X:pass
 return bs
def pa(p):
 f,w,_=p.split();a=[0]*4
 for i,h in enumerate(f):
  if h!='.':a['bBwW'.index(h)]|=1<<i
 return a[0],a[1],a[2],a[3],w=='w'
def ms(v):return ''.join(chr(97+F[s])+str(R[s]+1) for s in v[0])
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def po(t,y):
 r=u.Request(E+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except Exception:return None
while 1:
 g=po("/game",{}) or sys.exit(1)
 if g["status"]=="done":break
 while g["status"]=="your_move":
  a,b,c_,d,s=pa(g["position"]);r=po("/move",{"game":g["game"],"move":ms(ch(a,b,c_,d,s))})
  g=r or po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
