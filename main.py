import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("x")
F="abcdefgh"
BUD=35000
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as s:return json.load(s)
 except E.HTTPError as x:sys.exit(f"{p}:{x.code}")
A=[];J=[];P=[];K=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;a=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   a.append(r2*4+(f2-r2%2)//2);r3,f3=r+2*dr,f+2*df
   j.append(r3*4+(f3-r3%2)//2 if 0<=r3<8 and 0<=f3<8 else -1)
  else:a.append(-1);j.append(-1)
 A.append(a);J.append(j)
 P.append(r*5+(6 if 2<=r<=5 and 2<=f<=5 else 0)+(4 if r==0 else 0))
 K.append(8 if 2<=r<=5 and 2<=f<=5 else 0)
I=10**9;M=10**6;N=[0];T={}
def D(p):return (0,1) if p==1 else (2,3) if p==-1 else (0,1,2,3)
def jg(B,s,i,p,pa,ta,o):
 f=False
 for d in D(p):
  m=A[i][d];l=J[i][d]
  if m>=0 and l>=0 and B[m]*s<0 and B[l]==0:
   f=True
   if abs(p)==1 and ((s==1 and l//4==7) or (s==-1 and l//4==0)):o.append((pa+[l],ta+[m]))
   else:
    C=list(B);C[m]=0;C[i]=0;C[l]=p;jg(C,s,l,p,pa+[l],ta+[m],o)
 if not f and len(pa)>1:o.append((pa,ta))
def cp(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:jg(B,s,i,p,[i],[],o)
 return o
def qu(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:
   for d in D(p):
    t=A[i][d]
    if t>=0 and B[t]==0:o.append(([i,t],[]))
 return o
def mv(B,s):
 c=cp(B,s);return c if c else qu(B,s)
def hm(B,s):
 for i,p in enumerate(B):
  if p*s>0:
   for d in D(p):
    t=A[i][d]
    if t>=0 and B[t]==0:return True
 return False
def mk(B,m,s):
 pa,ta=m;p=B[pa[0]];v=[B[t] for t in ta];B[pa[0]]=0
 for t in ta:B[t]=0
 l=pa[-1];c=abs(p)==1 and ((s==1 and l//4==7) or (s==-1 and l//4==0))
 if c:p*=2
 B[l]=p;return (pa[0],p,v,c,l)
def um(B,m,i):
 pa,ta=m;f,pp,v,c,l=i;B[l]=0
 for t,x in zip(ta,v):B[t]=x
 B[f]=pp//2 if c else pp
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p==1:t+=100+P[i]
  elif p==2:t+=175+K[i] # king 175: trial0 Elo 987; 200 gave 968
  elif p==-1:t-=100+P[31-i]
  elif p==-2:t-=175+K[31-i]
 return t*s
class S(Exception):pass
def qs(B,s,a,b,pl):
 N[0]+=1
 if N[0]>BUD:raise S
 st=ev(B,s)
 if st>=b:return b
 if st>a:a=st
 c=cp(B,s)
 if not c:
  return -M+pl if not hm(B,s) else a
 for m in c:
  i=mk(B,m,s);sc=-qs(B,-s,-b,-a,pl+1);um(B,m,i)
  if sc>=b:return b
  if sc>a:a=sc
 return a
def sr(B,s,d,a,b,pl):
 N[0]+=1
 if N[0]>BUD:raise S
 if d==0:return qs(B,s,a,b,pl)
 k=(bytes([p+2 for p in B]),s,d);e=T.get(k);bm=None
 if e:
  sc,fl,bm=e
  if fl==0:return sc
  if fl==1 and sc>=b:return sc
  if fl==-1 and sc<=a:return sc
 m=mv(B,s)
 if not m:return -M+pl
 m.sort(key=lambda x:(x!=bm,-len(x[1])) if bm else -len(x[1]))
 be=-I;bt=m[0];al=a
 for x in m:
  i=mk(B,x,s);sc=-sr(B,-s,d-1,-b,-al,pl+1);um(B,x,i)
  if sc>be:be=sc;bt=x
  if sc>al:al=sc
  if al>=b:break
 T[k]=(be,0 if a<be<b else (1 if be>=b else -1),bt)
 return be
def ps(po):
 t=po.split();B=[0]*32;mp={'b':1,'B':2,'w':-1,'W':-2}
 for i,c in enumerate(t[0]):B[i]=mp.get(c,0)
 return B,1 if t[1]=='b' else -1
def sn(i):
 r=i//4;f=(i%4)*2+r%2;return F[f]+str(r+1)
def ch(B,s,le):
 m=mv(B,s)
 if not m:return le[0]
 if len(m)==1:return "".join(sn(x) for x in m[0][0])
 be=m[0];N[0]=0
 for d in range(1,30):
  try:
   al=-I;cu=None
   for x in m:
    i=mk(B,x,s);sc=-sr(B,-s,d-1,-I,-al,1);um(B,x,i)
    if sc>al:al=sc;cu=x
   be=cu
  except S:break
 return "".join(sn(x) for x in be[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,s=ps(g["position"]);v=ch(B,s,g["legal_moves"]);g=post("/move",{"game":g["game"],"move":v})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
