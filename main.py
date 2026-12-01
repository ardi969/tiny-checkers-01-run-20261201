import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
C=12000
M=100000
K=130
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
A=[0,0,2,4,7,11,16,0]
N=[0]*32;W=[0]*32
for q in range(32):
 r=q//4;f=q%4*2+r%2;m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 N[q]=m;c=min(f,7-f)+min(r,7-r);W[q]=3*c-6
def n(s):
 r=s//4;return F[s%4*2+r%2]+str(r+1)
def p(z):
 s,d,q=z.split();b=[0]*32
 for i,c in enumerate(s):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b,1 if d=='b' else-1,int(q)
def j(b,s,g,D,w,a,h,o):
 y=0
 for d in D:
  m=S[s][d];t=J[s][d]
  if t<0:continue
  v=b[m]
  if v*w>=0 or b[t]:continue
  y=1;b[m]=0;b[s]=0;b[t]=g
  if abs(g)==1 and(t>=28 if w>0 else t<4):o.append((a+(t,),h+(m,)))
  else:j(b,t,g,D,w,a+(t,),h+(m,),o)
  b[m]=v;b[s]=g;b[t]=0
 if not y and h:o.append((a,h))
def g(b,w):
 c=[];q=[]
 for s in range(32):
  v=b[s]
  if v*w<=0:continue
  D=(0,1,2,3)if abs(v)==2 else((0,1)if w>0 else(2,3))
  j(b,s,v,D,w,(s,),(),c)
  for d in D:
   t=S[s][d]
   if t>=0 and not b[t]:q.append(((s,t),()))
 return c or q
def a(b,m,w):
 x,y=m;z=b[:];v=z[x[0]];z[x[0]]=0
 for t in y:z[t]=0
 if abs(v)==1 and(x[-1]>=28 if w>0 else x[-1]<4):v=w*2
 z[x[-1]]=v;return z
def e(b,w):
 m=t=n=0
 for s,v in enumerate(b):
  if v:
   n+=1
   if v>0:m+=100 if v==1 else K;t+=N[s] if v==1 else W[s]
   else:m-=100 if v==-1 else K;t-=N[31-s] if v==-1 else W[31-s]
 r=m*(24-n);r=r//96 if r>=0 else-(-r//96);s=m+t+r
 return s if w>0 else-s
class X(Exception):pass
D=0;T={};L={};H=[0]*2048
def o(b,v,w,y,z):
 l=L.get(y)or(None,None)
 def k(m):
  x,t=m;u=0
  for q in t:u+=(0,100,K)[abs(b[q])]
  c=1 if abs(b[x[0]])==1 and(x[-1]>=28 if w>0 else x[-1]<4)else 0
  h=H[(0 if w>0 else 1024)+x[0]*32+x[-1]]
  return(10**7 if z and m==z else 9000 if m==l[0] else 8000 if m==l[1] else 0)+u*100+c*50+h
 return sorted(v,key=k,reverse=True)
def f(b,w,d,A,B,y,q,G):
 global D
 D+=1
 if D>C:raise X
 if q>=40 or G>=400:return 0
 v=g(b,w)
 if not v:return-M+y
 if d<=0 and not v[0][1]:return e(b,w)
 k=(bytes([x+2 for x in b]),w);t=T.get(k);z=None
 if t:
  _,s,F2,z2=t
  if t[0]>=d:
   if s>M-200:s-=y
   elif s<-M+200:s+=y
   if F2==0:return s
   if F2==1 and s>=B:return s
   if F2==2 and s<=A:return s
  z=z2
 A0=A;B2=-M-1;R=None
 for i,m in enumerate(o(b,v,w,y,z)):
  z2=a(b,m,w)
  if i==0:r=-f(z2,-w,d-1,-B,-A,y+1,0 if m[1]else q+1,G+1)
  else:
   r=-f(z2,-w,d-1,-A-1,-A,y+1,0 if m[1]else q+1,G+1)
   if A<r<B:r=-f(z2,-w,d-1,-B,-A,y+1,0 if m[1]else q+1,G+1)
  if r>B2:B2=r;R=m
  if r>A:A=r
  if A>=B:
   if not m[1]:
    H[(0 if w>0 else 1024)+m[0][0]*32+m[0][-1]]+=d*d+1
    l=L.get(y)
    if not l:L[y]=[m,None]
    elif l[0]!=m:L[y]=[m,l[0]]
   break
 s=B2
 if s>M-200:s+=y
 elif s<-M+200:s-=y
 F2=0 if B2>A0 and B2<B else 1 if B2>=B else 2
 if len(T)>200000:T.clear()
 T[k]=(d,s,F2,R)
 return B2
def c(b,w,q,G):
 global D
 v=g(b,w)
 if len(v)==1:return v[0]
 D=0;B=v[0]
 v.sort(key=lambda m:(sum((0,100,K)[abs(b[t])]for t in m[1]),abs(b[m[0][0]])==1 and(m[0][-1]>=28 if w>0 else m[0][-1]<4)),reverse=True)
 for d in range(1,65):
  A=-M-1;S={}
  try:
   for m in v:
    r=-f(a(b,m,w),-w,d-1,-M-1,-A,1,0 if m[1]else q+1,G+1)
    S[m]=r
    if r>A:A=r;B=m
  except X:break
  if A>=M-200:break
  v.sort(key=lambda m:S.get(m,-M-1),reverse=True)
 return B
def P(p,y):
 r=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as s:return json.load(s)
 except Exception:sys.exit(1)
while 1:
 h=P("/game",{})
 if h["status"]=="done":break
 while h["status"]=="your_move":
  b,w,q=p(h["position"])
  m=c(b,w,q,h["plies"])
  s="".join(n(x)for x in m[0])
  if s not in h["legal_moves"]:s=h["legal_moves"][0]
  h=P("/move",{"game":h["game"],"move":s})
print(h.get('wins'),h.get('draws'),h.get('losses'),file=sys.stderr)
