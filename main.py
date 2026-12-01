import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
SQ=[];D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;SQ.append(F[f]+str(r+1));d=[]
 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1)):
  a=l=-1
  if 0<=r+dr<8 and 0<=f+df<8 and (r+dr+f+df)%2==0:a=(r+dr)*4+(f+df-(r+dr)%2)//2
  if 0<=r+2*dr<8 and 0<=f+2*df<8 and (r+2*dr+f+2*df)%2==0:l=(r+2*dr)*4+(f+2*df-(r+2*dr)%2)//2
  d.append((dr,a,l))
 D.append(d)
IX={s:i for i,s in enumerate(SQ)}
V=[0,100,175,100,175]
TT={};ND=[0];LIM=35000
class A(Exception):pass
def jm(b,i,p,q,w):
 r=[]
 for dr,a,l in D[i]:
  if a<0 or l<0 or b[l] or not b[a] or (b[a]<3)==(p<3):continue
  if p%2==1 and ((p==1 and dr<0) or (p==3 and dr>0)):continue
  c=b[:];c[i]=0;c[a]=0;c[l]=p
  t=q+(l,);u=w+(a,)
  if (p==1 and l>27) or (p==3 and l<4):r.append((t,u));continue
  e=jm(c,l,p,t,u)
  r+=e if e else [(t,u)]
 return r
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==0):
   for q,w in jm(b,i,p,(i,),()):c.append((q,w))
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==0):
   for dr,a,l in D[i]:
    if a>=0 and not b[a] and (p%2==0 or (p==1)==(dr>0)):m.append(((i,a),()))
 return m
def ap(b,m):
 q,w=m;c=b[:];p=c[q[0]];c[q[0]]=0
 for x in w:c[x]=0
 e=q[-1]
 if p==1 and e>27:p=2
 if p==3 and e<4:p=4
 c[e]=p;return c
def ev(b):
 s=0;n=0;kb=0;kw=0
 for i,p in enumerate(b):
  if p==1:s+=100+8*(i//4)+(25 if i>23 else 0)+(4 if i<4 else 0);n+=1
  elif p==2:s+=175;kb+=1;n+=1
  elif p==3:s-=100+8*(7-i//4)+(25 if i<8 else 0)+(4 if i>27 else 0);n+=1
  elif p==4:s-=175;kw+=1;n+=1
 return s+(85*(kb-kw) if n<=8 else 0)
def sr(b,s,d,al,be,nc,pl):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if nc>=40 or pl>=400:return 0
 if d<=0:return qs(b,s,al,be,pl,0)
 k=(tuple(b),s,d);e=TT.get(k)
 if e:
  v,f,m=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=al:return v
 ms=gen(b,s)
 if not ms:return -99999+pl
 if e and e[2] in ms:ms.remove(e[2]);ms.insert(0,e[2])
 if len(ms)>1:ms.sort(key=lambda m:-sum(V[b[x]] for x in m[1]))
 bv=-10**9;bm=ms[0];ao=al
 for m in ms:
  v=-sr(ap(b,m),1-s,d-1,-be,-al,0 if m[1] else nc+1,pl+1)
  if v>bv:bv=v;bm=m
  if bv>al:al=bv
  if al>=be:break
 TT[k]=(bv,0 if ao<bv<be else 1 if bv>=be else 2,bm)
 return bv
def qs(b,s,al,be,pl,qd):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if pl>=400:return 0
 st=ev(b) if s==0 else -ev(b)
 if st>=be:return be
 if st>al:al=st
 if qd>12:return al
 ms=gen(b,s)
 if not ms or not ms[0][1]:return al
 if len(ms)>1:ms.sort(key=lambda m:-sum(V[b[x]] for x in m[1]))
 for m in ms:
  v=-qs(ap(b,m),1-s,-be,-al,pl+1,qd+1)
  if v>al:al=v
  if al>=be:break
 return al
def choose(b,s,legal,nc,pl):
 if len(legal)==1:return legal[0]
 ms=[]
 for m in legal:
  q=tuple(IX[m[i:i+2]] for i in range(0,len(m),2));w=[]
  for a,c in zip(q,q[1:]):
   if abs(a//4-c//4)==2:
    ar=a//4;af=(a%4)*2+ar%2;cr=c//4;cf=(c%4)*2+cr%2
    mr=(ar+cr)//2;mf=(af+cf)//2
    w.append(mr*4+(mf-mr%2)//2)
  ms.append(((q,tuple(w)),m))
 ND[0]=0;TT.clear()
 best=ms[0]
 for d in (2,4,6,8,10,12):
  try:
   cb=None;cv=-10**9
   for mv,st in ms:
    v=-sr(ap(b,mv),1-s,d-1,-10**9,10**9,0 if mv[1] else nc+1,pl+1)
    if v>cv:cv=v;cb=(mv,st)
   best=cb
  except A:break
 return best[1]
def post(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={"Content-Type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  f=g["position"].split();b=[".bBwW".index(c) for c in f[0]]
  g=post("/move",{"game":g["game"],"move":choose(b,0 if f[1]=="b" else 1,g["legal_moves"],int(f[2]),g["plies"])})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
