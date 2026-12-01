import os,json,urllib.request as R
E=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=R.Request(E+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.load(R.urlopen(q))
def nm(i):return chr(97+i%8)+str(i//8+1)
def jp(B,i,p,s,a):
 r,f=i//8,i%8;o=[]
 for dr in((-1,1)if abs(p)==2 else(s,)):
  for df in(-1,1):
   x,y=r+dr,f+df;u,v=r+2*dr,f+2*df
   if 0<=u<8 and 0<=v<8:
    j=x*8+y;k=u*8+v
    if B[j]*s<0 and B[k]==0:
     w=B[j];B[j]=0;B[i]=0;B[k]=p
     if abs(p)==1 and u==(7 if s>0 else 0):o.append(a+(k,))
     else:
      z=jp(B,k,p,s,a+(k,));o+=z if z else[a+(k,)]
     B[j]=w;B[i]=p;B[k]=0
 return o
def gn(B,s):
 c=[]
 for i,p in enumerate(B):
  if p*s>0:c+=jp(B,i,p,s,(i,))
 if c:return c
 q=[]
 for i,p in enumerate(B):
  if p*s>0:
   r,f=i//8,i%8
   for dr in((-1,1)if abs(p)==2 else(s,)):
    for df in(-1,1):
     x,y=r+dr,f+df
     if 0<=x<8 and 0<=y<8 and B[x*8+y]==0:q.append((i,x*8+y))
 return q
def do(B,m):
 p=B[m[0]];B[m[0]]=0;c=[]
 for a,b in zip(m,m[1:]):
  if abs(b-a)>10:j=(a+b)//2;c.append((j,B[j]));B[j]=0
 B[m[-1]]=2 if p==1 and m[-1]//8==7 else-2 if p==-1 and m[-1]//8==0 else p
 return c
def un(B,m,c,p):
 B[m[0]]=p;B[m[-1]]=0
 for j,v in c:B[j]=v
def ev(B):
 m=0;n=0
 for i,v in enumerate(B):
  if v:
   n+=1;r,f=i//8,i%8;a=r if v>0 else 7-r
   q=(6*a if abs(v)==1 else 0)+(4 if 2<=f<=5 else 0)
   if abs(v)==1 and((v>0 and r==0)or(v<0 and r==7)):q+=6
   m+=((100 if abs(v)==1 else 130)+q)*(1 if v>0 else-1)
 return m+m*(24-n)//32
class X(Exception):pass
N=[0];T={};K={};H={}
def S(B,s,d,a,b,pl):
 if N[0]>=12000:raise X
 N[0]+=1
 k=(tuple(B),s);t=T.get(k)
 if t and t[0]>=d:
  if t[3]==0:return t[1]
  if t[3]==1 and t[1]>=b:return t[1]
  if t[3]==2 and t[1]<=a:return t[1]
 mv=gn(B,s)
 if not mv:return-9999+pl
 if d<=0:
  mv=[x for x in mv if abs(x[1]-x[0])>10]
  if not mv:return ev(B)*s
 bm=t[2] if t else None
 mv.sort(key=lambda m:(9999 if m==bm else 0)+(500 if abs(m[1]-m[0])>10 else 0)+100*abs(B[(m[0]+m[1])//2])+(300 if m in K.get(pl,())else 0)+H.get(m,0),reverse=True)
 ao=a;be=None
 for m in mv:
  p=B[m[0]];c=do(B,m);v=-S(B,-s,d-1,-b,-a,pl+1);un(B,m,c,p)
  if v>a:a=v;be=m
  if a>=b:
   if abs(m[1]-m[0])<=10:
    K[pl]=[m]+[x for x in K.get(pl,[])if x!=m][:1]
    H[m]=H.get(m,0)+d*d
   break
 if len(T)>80000:T.clear()
 T[k]=(d,a,be,0 if ao<a<b else 1 if a>=b else 2)
 return a
def rt(B,s,mv):
 if len(mv)==1:return mv[0]
 N[0]=0;K.clear();bm=mv[0]
 t=T.get((tuple(B),s))
 if t and t[2] in mv:mv.remove(t[2]);mv.insert(0,t[2])
 try:
  for d in range(1,30):
   a=-10000;bb=None
   for m in mv:
    p=B[m[0]];c=do(B,m);v=-S(B,-s,d-1,-10000,-a,1);un(B,m,c,p)
    if v>a:a=v;bb=m
   if bb:bm=bb;mv.remove(bm);mv.insert(0,bm)
 except X:pass
 return bm
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':break
  n=g['game'];s=1 if g['colour']=='black' else-1
  while g.get('status')=='your_move':
   z=g['position'].split();B=[0]*64
   for i,ch in enumerate(z[0]):
    r=i//4;f=2*(i%4)+(r&1);B[r*8+f]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
   mv=gn(B,s)
   if not mv:P('/resign',{'game':n});break
   lg=g.get('legal_moves')or[''.join(nm(x)for x in m)for m in mv]
   st=''.join(nm(x)for x in rt(B,s,mv))
   if st not in lg:st=lg[0]
   g=P('/move',{'game':n,'move':st})
if __name__=='__main__':main()
