import json,os,urllib.request as rq
U=os.environ.get("MAKEFUN_ENV_URL")
SQ=[(2*k+(r&1),r) for r in range(8) for k in range(4)]
IX={s:i for i,s in enumerate(SQ)}
MR=[IX[(7-f,7-r)] for f,r in SQ]
ST=[];JM=[];FS=[];FJ=[]
for i,(f,r) in enumerate(SQ):
 s=[];j=[];a=[[],[]];b=[[],[]]
 for x in(-1,1):
  for y in(-1,1):
   m=IX.get((f+x,r+y));l=IX.get((f+2*x,r+2*y))
   if m is not None: s.append(m);a[y<0].append(m)
   if l is not None: j.append((m,l));b[y<0].append((m,l))
 ST.append(s);JM.append(j);FS.append(a);FJ.append(b)
PA=[[0]*32 for _ in range(5)]
MV=[0,100,285,-100,-285]
for i,(f,r) in enumerate(SQ):
 v=(0,3,6,10,15,21,28,0)[r]+(4 if 2<=f<=5 else 0)+(6 if r==0 else 0)+(8 if r==6 else 0)
 w=7 if 3<=r<=4 and 2<=f<=5 else 3 if 2<=r<=5 and 1<=f<=6 else 0
 PA[1][i]=100+v;PA[2][i]=285+w;PA[3][MR[i]]=-100-v;PA[4][i]=-285-w
def J(bd,i,v,sd,p,c,o):
 fd=False
 for m,l in (JM[i] if v%2==0 else FJ[i][sd]):
  e=bd[m]
  if e and (e<3)!=(sd==0) and bd[l]==0:
   fd=True;bd[m]=0;bd[i]=0;bd[l]=v;p.append(l);c.append(m)
   if (v==1 and l>27) or (v==3 and l<4): o.append((p[:],c[:],1))
   elif not J(bd,l,v,sd,p,c,o): o.append((p[:],c[:],0))
   p.pop();c.pop();bd[m]=e;bd[i]=v;bd[l]=0
 return fd
def G(bd,sd):
 o=[];q=[]
 for i in range(32):
  v=bd[i]
  if v and (v<3)==(sd==0):
   J(bd,i,v,sd,[i],[],o)
   for t in (ST[i] if v%2==0 else FS[i][sd]):
    if bd[t]==0: q.append(([i,t],[],1 if (v==1 and t>27) or (v==3 and t<4) else 0))
 return o or q
def D(bd,mv):
 p,c,cr=mv;s=p[0];e=p[-1];v=bd[s];cv=[bd[x] for x in c]
 bd[s]=0
 for x in c: bd[x]=0
 bd[e]=v+1 if cr and v%2==1 else v
 return (s,e,v,c,cv)
def N(bd,mv,u):
 s,e,v,c,cv=u;bd[s]=v;bd[e]=0
 for j,x in enumerate(c): bd[x]=cv[j]
def V(bd,sd):
 s=0;mat=0;n=0
 for i,v in enumerate(bd):
  if v: s+=PA[v][i];mat+=MV[v];n+=1
 if n<12: s+=mat*(12-n)//16
 return s if sd==0 else -s
I=10**9
A=ValueError
TT={};ND=[0];BD=[14000]
def Q(bd,sd,a,b,ncp,ply,mv):
 ND[0]+=1
 if ND[0]>BD[0]: raise A
 if ncp>=40: return 0
 if not mv: return -100000+ply
 if not mv[0][1]: return V(bd,sd)
 best=-I
 for m in mv:
  u=D(bd,m);sc=-Q(bd,1-sd,-b,-a,0,ply+1,G(bd,1-sd));N(bd,m,u)
  if sc>best: best=sc
  if sc>a: a=sc
  if a>=b: break
 return best
def S(bd,sd,d,a,b,ncp,ply):
 ND[0]+=1
 if ND[0]>BD[0]: raise A
 if ncp>=40: return 0
 key=(bytes(bd),sd,ncp if ncp>31 else 0)
 e=TT.get(key);tm=None
 if e:
  tm=e[3]
  if e[0]>=d:
   if e[2]==0: return e[1]
   if e[2]==1: a=max(a,e[1])
   else: b=min(b,e[1])
   if a>=b: return e[1]
 mv=G(bd,sd)
 if not mv: return -100000+ply
 if d<=0: return Q(bd,sd,a,b,ncp,ply,mv)
 mv.sort(key=lambda m:(0 if m==tm else 1,-sum(300 if bd[c]%2==0 else 100 for c in m[1]),-m[2]))
 best=-I;bm=None;aa=a
 for m in mv:
  u=D(bd,m);sc=-S(bd,1-sd,d-1,-b,-aa,0 if m[1] else ncp+1,ply+1);N(bd,m,u)
  if sc>best: best=sc;bm=m
  if sc>aa: aa=sc
  if aa>=b: break
 TT[key]=(d,best,0 if a<best<b else 2 if best<=a else 1,bm)
 return best
def P(bd,sd,ncp,cd,pl=0):
 if len(cd)==1: return cd[0]
 if len(TT)>150000: TT.clear()
 b=30000 if sum(map(bool,bd))<=10 else 14000
 if pl>=180: b//=5
 elif pl>=80: b//=2
 BD[0]=b;ND[0]=0;best=cd[0];d=1
 while d<40:
  bb=None;bs=-I;a=-I
  try:
   b2=bd[:]
   for m in cd:
    u=D(b2,m);sc=-S(b2,1-sd,d-1,-I,-a,0 if m[1] else ncp+1,1);N(b2,m,u)
    if sc>bs: bs=sc;bb=m
    if sc>a: a=sc
  except A: break
  best=bb;cd=[bb]+[m for m in cd if m!=bb];d+=1
 return best
def post(p,b):
 q=rq.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with rq.urlopen(q) as r: return json.load(r)
if U:
 while True:
  g=post("/game",{})
  if g["status"]=="done": break
  while g["status"]=="your_move":
   p=g["position"].split();bd=[".bBwW".index(c) for c in p[0]];sd=0 if p[1]=="b" else 1
   mv=P(bd,sd,int(p[2]),G(bd,sd),g["plies"])
   ms="".join(chr(97+SQ[i][0])+str(SQ[i][1]+1) for i in mv[0])
   if ms not in g["legal_moves"]: ms=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":ms})
