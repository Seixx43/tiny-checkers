import os,json,urllib.request as u
F='abcdefgh';M=100000;I=M+1000;KV=130;NB=12000
S=[-1]*128;J=[-1]*128
D=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
C=(0xF0000000,15)
P=[ord(c)-34 for c in'!*&*"""!#\'\'$&))%(,,)-00,1222"""!']
Q=[ord(c)-40 for c in'"(+%(.+%(.1+.41++14.+1.(%+.(%+("']
def E(B,W,K,s):
 a=b=0
 for m,g in((B,1),(W,-1)):
  while m:
   t=m&-m;q=t.bit_length()-1;m^=t;z=q if g>0 else 31-q
   if K&t:a+=g*KV;b+=g*Q[z]
   else:a+=g*100;b+=g*P[z]
 return a+b if s==0 else-a-b
def parse(t):
 p=t.split();B=W=K=0
 for i,c in enumerate(p[0]):
  if c=='.':continue
  x=1<<i
  if c in'bB':B|=x
  else:W|=x
  if c in'BW':K|=x
 return B,W,K,0 if p[1]=='b' else 1,int(p[2])
def jumps(s,q,k,f,l,o,t,a,c,out,path):
 j=False
 for d in range(f,l+1):
  n=J[q*4+d]
  if n<0 or o>>n&1:continue
  h=S[q*4+d];H=1<<h
  if not t>>h&1:continue
  j=True;u=a|H
  if not k and c>>n&1:out.append((s,n,u,1,path+(n,)))
  else:jumps(s,n,k,f,l,o&~H,t&~H,u,c,out,path+(n,))
 if not j and a:out.append((s,q,a,0,path))
def G(k,s):return(0,3)if k else(0,1)if s==0 else(2,3)
def gen(B,W,K,s):
 a=B if s==0 else W;b=W if s==0 else B;o=B|W;c=C[s];out=[];m=a
 while m:
  t=m&-m;q=t.bit_length()-1;m^=t;f,l=G(K&t,s);jumps(q,q,K&t,f,l,o^t,b,0,c,out,(q,))
 if out:
  e={}
  for x in out:e.setdefault(x[:3],x)
  return list(e.values())
 m=a
 while m:
  t=m&-m;q=t.bit_length()-1;m^=t;k=K&t;f,l=G(k,s)
  for d in range(f,l+1):
   n=S[q*4+d]
   if n>=0 and not o>>n&1:out.append((q,n,0,not k and c>>n&1,(q,n)))
 return out
def A(B,W,K,d,q,p,c):
 f=p&31;t=(p>>5)&31;X=1<<f;Y=1<<t;v=K&X
 if d==0:B=(B^X)|Y;W&=~c
 else:W=(W^X)|Y;B&=~c
 k=K&~c
 if v:k^=X|Y
 elif p>>10&1:k|=Y
 return B,W,k,1-d,0 if c else q+1
T={};KL=[-1]*512;HI=[0]*2048;ND=[0];AB=[0];BG=0
def nx(B,W,K,d,q,g,p,e,a,b,y):
 ND[0]+=1
 if BG and ND[0]>=BG:AB[0]=1;return 0
 if q>=40:return 0
 v=gen(B,W,K,d)
 if not v:return -M+y
 if g>=p:return 0
 z=v[0][2]!=0
 if e<=0 and not z:return E(B,W,K,d)
 if e<0:e=0
 key=(B,W,K,d,q);tp=-1;en=T.get(key)
 if en:
  d0,s0,fl,tp=en
  if d0>=e:
   x=s0
   if x>M-128:x-=y
   elif x<-M+128:x+=y
   if fl==1 or fl==2 and x>=b or fl==3 and x<=a:return x
 k0=KL[y];hb=d*1024;sc=[]
 for (f,t,c,w,pa) in v:
  P=f|(t<<5)|(w<<10)
  if P==tp:o=200
  elif c:o=100+(c.bit_count()*4+(c&K).bit_count())+(1 if w else 0)
  elif w:o=90
  elif P==k0:o=81
  else:o=min(HI[hb+(P&1023)],79)
  sc.append((-o,P,c))
 sc.sort();a0=a;be=-I;bp=sc[0][1]
 for (_,P,c) in sc:
  B2,W2,K2,d2,q2=A(B,W,K,d,q,P,c)
  x=-nx(B2,W2,K2,d2,q2,g+1,p,e-1,-b,-a,y+1)
  if AB[0]:return 0
  if x>be:be,bp=x,P
  if x>a:a=x
  if a>=b:
   if c==0 and not P>>10&1:KL[y]=P;HI[d*1024+(P&1023)]+=e*e+1
   break
 x=be
 if x>M-128:x+=y
 elif x<-M+128:x-=y
 T[key]=(e,x,3 if be<=a0 else 2 if be>=b else 1,bp)
 return be
def rt(B,W,K,d,q,g,p,v):
 if len(v)==1:return v[0]
 global T,KL,HI,BG
 T={};KL=[-1]*512;HI=[0]*2048;ND[0]=0
 o=list(v);be=o[0]
 for i in range(1,65):
  BG=0 if i==1 else NB;AB[0]=0;a=-I;cc=[]
  for (f,t,c,w,pa) in o:
   P=f|(t<<5)|(w<<10)
   B2,W2,K2,d2,q2=A(B,W,K,d,q,P,c)
   x=-nx(B2,W2,K2,d2,q2,g+1,p,i-1,-I,-a,1)
   if AB[0]:break
   cc.append((x,(f,t,c,w,pa)))
   if x>a:a=x
  if AB[0]:break
  cc.sort(key=lambda z:-z[0]);o=[z[1] for z in cc];be=o[0]
  if cc[0][0]>=M-128:break
 return be
U=os.environ['MAKEFUN_ENV_URL'];p=os.getenv('MAKEFUN_PROMPT_FILE')
if p:open(p).read()
def post(p,b):
 return json.loads(u.urlopen(U+p,json.dumps(b).encode()).read())
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  B,W,K,s,q=parse(g['position']);legal=g['legal_moves']
  if len(legal)==1:mv=legal[0]
  else:
   v=gen(B,W,K,s)
   if not v:
    g=post('/resign',{'game':g['game']});break
   f,t,c,w,pa=rt(B,W,K,s,q,g['plies'],g['max_plies'],v);mv=''.join(F[(x&3)*2+((x>>2)&1)]+str((x>>2)+1) for x in pa)
   if mv not in legal:mv=legal[0]
  try:g=post('/move',{'game':g['game'],'move':mv})
  except Exception:g=post('/game',{})
