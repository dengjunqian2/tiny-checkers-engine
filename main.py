import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
B=40000
M=100000
NB=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8 and (r1+f1)%2==0:
   n1=(r1<<2)+(f1>>1);r2,f2=r+2*dr,f+2*df
   n2=(r2<<2)+(f2>>1) if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0 else -1
   t.append((dr,n1,n2))
 NB.append(tuple(t))
P=[];K=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);v=6*r
 if r in(3,4) and f in(3,4):v+=6
 if r==0:v+=8
 if f%7==0:v+=2
 P.append(v);K.append(4 if 2<=r<=5 and 2<=f<=5 else 0)
P=tuple(P);K=tuple(K)
def n(s):return F[(s&3)*2+((s>>2)&1)]+str((s>>2)+1)
def S(x):
 f=ord(x[0])-97;r=ord(x[1])-49;return (r<<2)+(f>>1)
def J(b,s,p,d,path,out):
 cur=path[-1];k=p%2==0;f=1 if d==0 else -1;mv=False
 for dr,n1,n2 in NB[cur]:
  if not k and dr!=f:continue
  if n2<0:continue
  v=b[n1]
  if v and (v-1)//2!=d and b[n2]==0:
   mv=True;b[cur]=0;b[n1]=0;b[n2]=p;r2=n2>>2
   if not k and((d==0 and r2==7)or(d==1 and r2==0)):out.append(tuple(path+[n2]))
   else:J(b,n2,p,d,path+[n2],out)
   b[cur]=p;b[n1]=v;b[n2]=0
 if not mv and len(path)>1:out.append(tuple(path))
def G(b,d):
 c=[];q=[];f=1 if d==0 else -1
 for s in range(32):
  p=b[s]
  if not p or (p-1)//2!=d:continue
  k=p%2==0
  for dr,n1,n2 in NB[s]:
   if not k and dr!=f:continue
   v=b[n1]
   if v==0:q.append((s,n1))
   elif n2>=0 and b[n2]==0 and (v-1)//2!=d:J(b,s,p,d,[s],c);break
 return c,q
def H(a,c):
 ra,rc=a>>2,c>>2;fa=(a&3)*2+(ra&1);fc=(c&3)*2+(rc&1)
 return ((ra+rc)//2<<2)+((fa+fc)//2>>1)
def A(b,path):
 nb=b[:];p=nb[path[0]];nb[path[0]]=0
 for a,c in zip(path,path[1:]):
  if abs((c>>2)-(a>>2))==2:nb[H(a,c)]=0
 r=path[-1]>>2
 if p==1 and r==7:p=2
 elif p==3 and r==0:p=4
 nb[path[-1]]=p
 return nb
def E(b,d):
 s=0;n=0
 for i,p in enumerate(b):
  if p:n+=1
  if p==1:s+=100+P[i]
  elif p==2:s+=200+K[i]
  elif p==3:s-=100+P[31-i]
  elif p==4:s-=200+K[31-i]
 v=s if d==0 else -s
 return v+v*(24-n)//24
N=0;T={}
class X(Exception):pass
def Q(b,d,a,be,cp):
 global N;N+=1
 if N>=B:raise X
 s=E(b,d)
 if s>=be:return be
 if s>a:a=s
 for m in cp:
  z=A(b,m);nc,_=G(z,1-d)
  v=-Q(z,1-d,-be,-a,nc)
  if v>=be:return be
  if v>a:a=v
 return a
def R(b,d,dp,a,be,pl):
 global N;N+=1
 if N>=B:raise X
 cp,qu=G(b,d)
 mv=cp if cp else qu
 if not mv:return -M+pl
 if dp<=0:return Q(b,d,a,be,cp)
 k=(bytes(b),d);y=T.get(k);tm=None
 if y and y[0]>=dp:
  _,v,fl,tm=y
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=a:return v
 o=[]
 if tm is not None and tm in mv:mv.remove(tm);o.append(tm)
 if cp:
  vs=[b[H(m[0],m[1])] for m in mv]
  o+=[m for m,v in zip(mv,vs) if v%2==0]+[m for m,v in zip(mv,vs) if v%2==1]
 else:
  gs=[P[m[1]]-P[m[0]] if d==0 else P[31-m[1]]-P[31-m[0]] for m in mv]
  o+=[m for m,g in zip(mv,gs) if g>0]+[m for m,g in zip(mv,gs) if g<=0]
 mv=o
 bs=-M;bm=mv[0];al=a
 for m in mv:
  v=-R(A(b,m),1-d,dp-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=m
  if bs>al:al=bs
  if al>=be:break
 T[k]=(dp,bs,2 if bs<=a else 1 if bs>=be else 0,bm)
 return bs
def C(b,d,legal):
 global N
 if len(legal)==1:return legal[0]
 ps=[tuple(S(m[j:j+2]) for j in range(0,len(m),2)) for m in legal]
 N=0;T.clear();best=ps[0]
 for dp in range(1,12):
  try:
   cb=best;cv=-M;al=-M
   for m in sorted(ps,key=lambda m:0 if m==best else 1):
    v=-R(A(b,m),1-d,dp-1,-M,-al,1)
    if v>cv:cv=v;cb=m
    if v>al:al=v
   best=cb
  except X:break
 return "".join(n(s) for s in best)
def post(p,body):
 r=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except e.HTTPError as x:sys.exit(f"{p}: HTTP {x.code} {x.read().decode(errors='replace')}")
def bd(pos):
 b=[0]*32
 for i,ch in enumerate(pos.split()[0]):b[i]={".":0,"b":1,"B":2,"w":3,"W":4}[ch]
 return b
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split()
  g=post("/move",{"game":g["game"],"move":C(bd(g["position"]),0 if f[1]=="b" else 1,g["legal_moves"])})
