import os,json,urllib.request as u
U=os.environ.get('MAKEFUN_ENV_URL','')
BUDGET=int(os.environ.get('CK_BUDGET','20000'))
FILES='abcdefgh'
def name_of(s):
 r=s>>2;return FILES[(s&3)*2+(r&1)]+str(r+1)
def sq_of(n):
 f=FILES.index(n[0]);r=int(n[1])-1;return (r<<2)+(f>>1)
A=[[] for _ in range(32)];J=[[] for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+d,f+e
  if 0<=a<8 and 0<=b<8:
   t=(a<<2)+(b>>1);A[s].append((t,d));c,g=r+2*d,f+2*e
   if 0<=c<8 and 0<=g<8:J[s].append((t,(c<<2)+(g>>1),d))
def jc(b,s,p,ph,o,d):
 f=1-d*2;h=0
 for m,l,g in J[s]:
  if p%2 and g!=f:continue
  q=b[m]
  if q and (q-1>>1)!=d and not b[l]:
   h=1;c=b[:];c[s]=0;c[m]=0
   if p%2 and (l>>2)==7-7*d:o.append(ph+(l,))
   else:c[l]=p;jc(c,l,p,ph+(l,),o,d)
 if not h and len(ph)>1:o.append(ph)
def gen(b,d):
 C=[]
 for s,p in enumerate(b):
  if p and (p-1>>1)==d:jc(b,s,p,(s,),C,d)
 if C:return C,[]
 Q=[]
 for s,p in enumerate(b):
  if p and (p-1>>1)==d:
   f=1-d*2
   for t,g in A[s]:
    if (p%2==0 or g==f) and not b[t]:Q.append((s,t))
 return [],Q
def ap(b,m,d):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for i in range(len(m)-1):
  a,e=m[i],m[i+1]
  if abs((a>>2)-(e>>2))==2:
   for x,l,g in J[a]:
    if l==e:c[x]=0
 l=m[-1]
 if p%2 and (l>>2)==7-7*d:p+=1
 c[l]=p;return c
def sc(b,m):
 v=0
 for i in range(len(m)-1):
  a,e=m[i],m[i+1]
  if abs((a>>2)-(e>>2))==2:
   for x,l,g in J[a]:
    if l==e:
     q=b[x];v+=300 if q%2==0 else 100
 p=b[m[0]]
 if p%2 and (m[-1]>>2)==7-7*((p-1)>>1):v+=50
 return v
def ev(b,d):
 s=0;n=0
 for q,p in enumerate(b):
  if p:
   n+=1;r=q>>2;f=(q&3)*2+(r&1);c=3-abs(2*f-7)//2
   if p==1:s+=100+5*r+2*c+(8 if r==0 else 0)
   elif p==3:s-=100+5*(7-r)+2*c+(8 if r==7 else 0)
   elif p==2:s+=200+2*c
   else:s-=200+2*c
 if n<12:s+=s*(12-n)//32
 return s*(1-2*d)
T={};N=[0]
class E(Exception):pass
def qs(b,d,a,be,pl,nc,qd):
 N[0]+=1
 if N[0]>BUDGET:raise E
 if nc>=40:return 0
 C,Q=gen(b,d)
 if C:
  if qd<=0:return ev(b,d)
  C.sort(key=lambda m:sc(b,m),reverse=True)
  v=-10**9
  for m in C:
   w=-qs(ap(b,m,d),1-d,-be,-a,pl+1,0,qd-1)
   if w>v:v=w
   if v>a:a=v
   if a>=be:break
  return v
 if not Q:return -99999+pl
 return ev(b,d)
def sr(b,d,dp,a,be,pl,nc):
 N[0]+=1
 if N[0]>BUDGET:raise E
 if nc>=40:return 0
 k=(bytes(b),d,nc);z=T.get(k);a0=a;b0=be
 if z and z[0]>=dp:
  if z[1]==0:return z[2]
  if z[1]==1:a=max(a,z[2])
  else:be=min(be,z[2])
  if a>=be:return z[2]
 if dp<=0:return qs(b,d,a,be,pl,nc,16)
 C,Q=gen(b,d);M=C if C else Q
 if not M:return -99999+pl
 M.sort(key=lambda m:((10000 if z and m==z[3] else 0)+sc(b,m)),reverse=True)
 v=-10**9;bm=None
 for m in M:
  w=-sr(ap(b,m,d),1-d,dp-1,-be,-a,pl+1,0 if abs((m[0]>>2)-(m[1]>>2))==2 else nc+1)
  if w>v:v=w;bm=m
  if v>a:a=v
  if a>=be:break
 fl=0 if a0<v<b0 else (1 if v>=b0 else 2)
 if k not in T or dp>=T[k][0]:T[k]=(dp,fl,v,bm)
 return v
def rt(b,d,dp,nc):
 C,Q=gen(b,d);M=C if C else Q
 M.sort(key=lambda m:sc(b,m),reverse=True)
 a=-10**9;bm=M[0]
 for m in M:
  w=-sr(ap(b,m,d),1-d,dp-1,-10**9,-a,1,0 if abs((m[0]>>2)-(m[1]>>2))==2 else nc+1)
  if w>a:a=w;bm=m
 return a,bm
def choose(b,d,legal,nc):
 C,Q=gen(b,d);M=C if C else Q
 if len(M)==1:return ''.join(name_of(s) for s in M[0])
 M.sort(key=lambda m:sc(b,m),reverse=True)
 N[0]=0;best=M[0]
 try:
  dp=1
  while dp<32:
   v,bm=rt(b,d,dp,nc);best=bm;dp+=1
 except E:pass
 return ''.join(name_of(s) for s in best)
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r,timeout=300))
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   p=g['position'].split(' ');b=['.bBwW'.index(c) for c in p[0]];d=p[1]!='b'
   mv=choose(b,d,g.get('legal_moves') or [],int(p[2]))
   if g.get('legal_moves') and mv not in g['legal_moves']:mv=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':main()
