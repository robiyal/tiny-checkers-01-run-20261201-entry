import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit(1)
S=[];J=[];NM=[];MB=[];MW=[];KB=[];DR=(range(4),(2,3),(0,1));L=lambda z:z[5]
for i in range(32):
 r,c=i//4,(i%4)*2+i//4%2
 NM.append('abcdefgh'[c]+str(r+1))
 MB.append(r*6+(4 if r==0 else 0));MW.append((7-r)*6+(4 if r==7 else 0));KB.append((min(c,7-c)+min(r,7-r))*4)
 s=[];j=[]
 for d,f in((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b=r+d,c+f;m=a*4+b//2 if 0<=a<8 and 0<=b<8 else -1;s.append(m);a+=d;b+=f;j.append((m,a*4+b//2) if m>=0 and 0<=a<8 and 0<=b<8 else(-1,-1))
 S.append(tuple(s));J.append(tuple(j))
MB=tuple(MB);MW=tuple(MW);KB=tuple(KB)
def P(t):
 m=k=o=p=0
 for i,ch in enumerate(t[:32]):
  if ch=='b':m|=1<<i
  elif ch=='B':k|=1<<i
  elif ch=='w':o|=1<<i
  elif ch=='W':p|=1<<i
 z=t.split();return m,k,o,p,0 if z[1]=='b' else 1,int(z[2])
def H(m,k,o,p,s):
 x=m|k;f=0;Q=m|k|o|p
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y
  for d in DR[0 if k>>q&1 else 1+s]:
   md,ld=J[q][d]
   if md>=0 and(o|p)>>md&1 and not Q>>ld&1:return 1
   if S[q][d]>=0 and not Q>>S[q][d]&1:f=2
 return f
def G(m,k,o,p,s,u):
 R=[];Q=m|k|o|p
 def C(q,mm,kk,oo,pp,g,ph,vc):
  f=0
  for d in DR[0 if g else 1+s]:
   md,ld=J[q][d]
   if md>=0 and(oo|pp)>>md&1 and not(mm|kk|oo|pp)>>ld&1:
    f=1;vk=3 if pp>>md&1 else 1
    a,b,c,D=mm,kk,oo,pp
    a&=~(1<<q);b&=~(1<<q);c&=~(1<<md);D&=~(1<<md)
    cr=ld>27 if s==0 else ld<4
    if g or not cr:
     if g:b|=1<<ld
     else:a|=1<<ld
     C(ld,a,b,c,D,g,ph+(ld,),vc+vk)
    else:
     b|=1<<ld;R.append((c,D,a,b,ph+(ld,),(-len(ph),-(vc+vk)),0))
  if not f and len(ph)>1:R.append((oo,pp,mm,kk,ph,(-len(ph)+1,-vc),0))
 x=m|k
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;C(q,m,k,o,p,k>>q&1,(q,),0)
 if R:R.sort(key=L);return R
 x=m|k
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y
  g=k>>q&1
  for d in DR[0 if g else 1+s]:
   ld=S[q][d]
   if ld>=0 and not Q>>ld&1:
    a,b,c,D=m,k,o,p;a&=~(1<<q);b&=~(1<<q)
    cr=ld>27 if s==0 else ld<4
    if g or cr:b|=1<<ld
    else:a|=1<<ld
    R.append((c,D,a,b,(q,ld),(not(g or cr),-(ld//4 if s==0 else 7-ld//4)),u+1))
 R.sort(key=L);return R
def W(x,A):
 v=0
 while x:
  y=x&-x;v+=A[y.bit_length()-1];x^=y
 return v
def V(m,k,o,p,s):
 a=m.bit_count();b=k.bit_count();c=o.bit_count();e=p.bit_count()
 d=(a-c)*100+(b-e)*300
 v=d+d*(24-a-b-c-e)//32
 A=MB if s==0 else MW;C=MW if s==0 else MB
 return v+W(m,A)+W(k,KB)-W(o,C)-W(p,KB)
N=0;B=20000;T={};K=[[0,0] for _ in range(31)]
def A(m,k,o,p,s,d,a,b,u):
 global N
 N+=1
 if u>=40:return 0
 if N>B:return V(m,k,o,p,s)
 z=m|k<<32|o<<64|p<<96|s<<128|u<<129
 t=T.get(z)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=b:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
 if d<=0:
  h=H(m,k,o,p,s)
  if h==0:return-9999-d
  if h==2:return V(m,k,o,p,s)
 g=G(m,k,o,p,s,u)
 if not g:return-9999-d
 if t:g.sort(key=lambda x:(x[4]!=t[3],x[4] not in K[d]))
 elif d>0:g.sort(key=lambda x:x[4] not in K[d])
 w=-99999;ao=a;bp=None
 for nm,nk,no,np,ph,ky,nu in g:
  v=-A(nm,nk,no,np,1-s,d-1,-b,-a,nu)
  if v>w:w=v;bp=ph
  if v>a:a=v
  if a>=b:
   if ky[0]>=0:K[d][1]=K[d][0];K[d][0]=ph
   break
 T[z]=(d,w,0 if ao<w<b else 1 if w>=b else 2,bp)
 return w
def BM(t):
 m,k,o,p,s,u=P(t)
 g=G(m,k,o,p,s,u) if s==0 else G(o,p,m,k,s,u)
 if not g:return None
 if len(g)==1:return g[0][4]
 global N,T
 N=0;T={}
 bp=g[0][4]
 for d in range(1,31):
  a=-20000;bv=-20000;cp=None
  for nm,nk,no,np,ph,ky,nu in g:
   v=-A(nm,nk,no,np,1-s,d-1,-20000,-a,nu)
   if v>bv:bv=v;cp=ph
   if v>a:a=v
  if N>B:break
  bp=cp
 return bp
def CH(t,L):
 p=BM(t);mv=''.join(NM[i] for i in p) if p else ''
 return mv if mv in L else L[0]
def post(q,b):
 r=R.Request(U+q,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with R.urlopen(r) as x:return json.load(x)
 except E.HTTPError as e:sys.exit(e.code)
if __name__=='__main__':
 while 1:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   g=post('/move',{'game':g['game'],'move':CH(g['position'],g['legal_moves'])})
