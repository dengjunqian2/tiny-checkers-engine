import json as j,os,sys,urllib.request as u
V=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("x")
def P(p,b):
 r=u.Request(V+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as s:return j.load(s)
 except Exception as e:sys.exit(str(e))
F="abcdefgh"
S=[];J=[];M=[[-1]*32 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;c=f+df
  s.append(a*4+(c-a%2)//2 if 0<=a<8 and 0<=c<8 else -1)
  a=r+2*dr;c=f+2*df
  q=a*4+(c-a%2)//2 if 0<=a<8 and 0<=c<8 else -1
  t.append(q)
  if q>=0:M[i][q]=s[-1]
 S.append(s);J.append(t)
PM=[];PK=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;c=f if f<4 else 7-f
 PM.append((6,10,3,5,4,6,8,8)[r]+2*c)
 PK.append(2*c)
D={'b':1,'B':2,'w':-1,'W':-2,'.':0}
def E(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i]
  elif p==2:t+=200+PK[i]
  elif p==-1:t-=100+PM[31-i]
  elif p==-2:t-=200+PK[31-i]
 return t
def jp(b,i,s,p,o):
 z=b[i];a=0
 for d in range(4):
  if abs(z)<2 and (d<2)!=(s>0):continue
  m=S[i][d];t=J[i][d]
  if m>=0 and t>=0 and b[t]==0 and b[m]*s<0:
   a=1;v=b[m];b[m]=0;b[i]=0;b[t]=z
   if (s>0 and t>=28) or (s<0 and t<4):o.append(p+[t])
   else:jp(b,t,s,p+[t],o)
   b[m]=v;b[i]=z;b[t]=0
 if not a and len(p)>1:o.append(p)
def cp(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,s,[i],o)
 return o
def gn(b,s):
 c=cp(b,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if abs(p)<2 and (d<2)!=(s>0):continue
    t=S[i][d]
    if t>=0 and b[t]==0:o.append([i,t])
 return o
def ap(b,m,s):
 n=b[:];z=n[m[0]];n[m[0]]=0
 for k in range(len(m)-1):
  q=M[m[k]][m[k+1]]
  if q>=0:n[q]=0
 n[m[-1]]=z
 if z==1 and m[-1]>=28:n[m[-1]]=2
 elif z==-1 and m[-1]<4:n[m[-1]]=-2
 return n
class O(Exception):pass
N=[0];BUD=22000;TT={};K=[[None,None] for _ in range(128)];H=[0]*1024
def ok(m,s,y):
 c=len(m)-1 if len(m)>2 or abs(m[1]//4-m[0]//4)==2 else 0
 if c:return 20000+100*c
 v=H[m[0]*32+m[1]]
 if m==K[y][0]:v+=6000
 elif m==K[y][1]:v+=5000
 return v+(PM[m[-1]]-PM[m[0]] if s>0 else PM[31-m[-1]]-PM[31-m[0]])
def ab(b,s,d,a,be,y):
 N[0]+=1
 if N[0]>BUD:raise O
 if d>0:
  k=(tuple(b),s);e=TT.get(k);t=None
  if e:
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:a=max(a,e[1])
    else:be=min(be,e[1])
    if a>=be:return e[1]
   t=e[3]
  mv=gn(b,s)
  if not mv:return -10000+y
  mv.sort(key=lambda m:-ok(m,s,y))
  if t is not None and t in mv:mv.remove(t);mv.insert(0,t)
 else:
  st=s*E(b)
  if st>=be:return be
  if st>a:a=st
  mv=cp(b,s)
  if not mv:return a
  mv.sort(key=lambda m:-len(m))
 a0=a;b0=be;bs=-10**9;bm=None
 for m in mv:
  v=-ab(ap(b,m,s),-s,d-1,-be,-a,y+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if d>0 and not(len(m)>2 or abs(m[1]//4-m[0]//4)==2):
    if K[y][0]!=m:K[y][1]=K[y][0];K[y][0]=m
    H[m[0]*32+m[1]]=min(H[m[0]*32+m[1]]+d*d,999)
   break
 if d>0 and (not e or e[0]<=d):TT[k]=(d,bs,2 if bs<=a0 else 1 if bs>=b0 else 0,bm)
 return bs if d>0 else a
def sq(n):
 f=ord(n[0])-97;r=int(n[1])-1
 return r*4+(f-r%2)//2
def nm(i):
 r=i//4;f=(i%4)*2+r%2
 return F[f]+str(r+1)
def rt(b,s,ms,d):
 a=-10**9;bm=None
 for m in ms:
  v=-ab(ap(b,m,s),-s,d-1,-10**9,10**9,1)
  if v>a:a=v;bm=m
 return bm
def ch(po,lg):
 if len(lg)<2:return lg[0]
 f=po.split();b=[D.get(c,0) for c in f[0]];s=1 if f[1]=='b' else -1
 ms=[[sq(x[i:i+2]) for i in range(0,len(x),2)] for x in lg]
 ms.sort(key=lambda m:-ok(m,s,0))
 global TT,K,H
 TT={};K=[[None,None] for _ in range(128)];H=[0]*1024;N[0]=0
 bs=ms[0];d=1
 while d<65:
  try:bs=rt(b,s,ms,d)
  except O:break
  ms=[bs]+[m for m in ms if m!=bs]
  if N[0]>=BUD:break
  d+=1
 return "".join(nm(i) for i in bs)
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
  print(g['game'],g['outcome'],file=sys.stderr)
 print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
