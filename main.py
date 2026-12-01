import json,os,sys,urllib.request as r,urllib.error as E
U=os.environ["MAKEFUN_ENV_URL"]
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3));T={};K=[0]*128;n=0;B=20000;M=100000
N=[tuple((e*4+f//2 if 0<=e<8 and 0<=f<8 else -1,g*4+h//2 if 0<=g<8 and 0<=h<8 else -1)for c,d in((1,-1),(1,1),(-1,-1),(-1,1))for e,f,g,h in[(q//4+c,(q%4)*2+q//4%2+d,q//4+2*c,(q%4)*2+q//4%2+2*d)])for q in range(32)]
P=tuple(100+i//4*6+(0<i%4<3)*2 for i in range(32))
O=tuple(170+(0<i%4<3)*2 for i in range(32))
S=["acegbdfh"[i%8]+str(i//4+1)for i in range(32)]
class A(Exception):pass
def J(b,q,p,s,t,c,o):
 f=0
 for d in D[p]:
  a,l=N[q][d]
  if a<0 or l<0 or b[l]:continue
  v=b[a]
  if not v or(v<3)==(s==1):continue
  f=1;b[a]=0;b[q]=0;z=p
  if(p==1 and l>=28)or(p==3 and l<4):z=p+1
  b[l]=z
  if z!=p:o.append((t+(l,),c+(a,)))
  else:J(b,l,z,s,t+(l,),c+(a,),o)
  b[l]=0;b[q]=p;b[a]=v
 if not f and c:o.append((t,c))
def C(b,s):
 o=[]
 for q in range(32):
  p=b[q]
  if p and(p<3)==(s==1):J(b,q,p,s,(q,),(),o)
 return o
def W(b,s):
 o=C(b,s)
 if o:return o,1
 for q in range(32):
  p=b[q]
  if p and(p<3)==(s==1):
   for d in D[p]:
    a,_=N[q][d]
    if a>=0 and not b[a]:o.append(((q,a),()))
 return o,0
def H(b,s):
 return any(p and(p<3)==(s==1)and any(N[q][d][0]>=0 and not b[N[q][d][0]]for d in D[p])for q,p in enumerate(b))
def V(b,s):
 v=0
 for i,p in enumerate(b):v+=P[i]if p==1 else O[i]if p==2 else-P[31-i]if p==3 else-O[31-i]if p==4 else 0
 return v if s==1 else -v
def Y(b,m):
 t,c=m;p=b[t[0]]
 for x in c:b[x]=0
 b[t[0]]=0
 if(p==1 and t[-1]>=28)or(p==3 and t[-1]<4):p+=1
 b[t[-1]]=p;return p
def Z(b,m,p,t):
 b[m[0][-1]]=0;b[m[0][0]]=p
 for c,q in zip(m[1],t):b[c]=q
def Q(b,s,a,l,c,y):
 global n;n+=1
 if n>B:raise A()
 if c>=40:return 0
 t=V(b,s)
 if t>=l:return l
 if t>a:a=t
 o=C(b,s)
 if not o:return -M+y if not H(b,s)else a
 o.sort(key=lambda m:-len(m[1]))
 for m in o:
  p=b[m[0][0]];k=[b[x] for x in m[1]];Y(b,m);v=-Q(b,4-s,-l,-a,0,y+1);Z(b,m,p,k)
  if v>=l:return l
  if v>a:a=v
 return a
def F(b,s,d,a,l,c,y):
 global n;n+=1
 if n>B:raise A()
 if c>=40:return 0,0
 k=(bytes(b),s,d,c);e=T.get(k)
 if e:
  j,v,f,_=e
  if v>M-1000:v-=y
  elif v<-M+1000:v+=y
  if f==0:return v,0
  if f==1 and v>a:a=v
  elif f==2 and v<l:l=v
  if a>=l:return v,0
 if d<=0:return Q(b,s,a,l,c,y),0
 if d<=2:
  if V(b,s)+130<a:return Q(b,s,a,l,c,y),0
 m,w=W(b,s)
 if not m:return -M+y,0
 if w:m.sort(key=lambda x:-len(x[1]))
 else:
  z=(K[2*y],K[2*y+1]);m.sort(key=lambda x:(0 if x in z else 1,-(1 if(b[x[0][0]]==1 and x[0][-1]>=28)or(b[x[0][0]]==3 and x[0][-1]<4)else 0)))
 h=0;u=-M-1;a0=a
 if e and e[3]in m:m.remove(e[3]);m.insert(0,e[3])
 for j,x in enumerate(m):
  p=b[x[0][0]];t=[b[q] for q in x[1]];Y(b,x)
  if j:
   v,_=F(b,4-s,d-1,-a-1,-a,0 if x[1]else c+1,y+1);v=-v
   if a<v<l:v,_=F(b,4-s,d-1,-l,-a,0 if x[1]else c+1,y+1);v=-v
  else:v,_=F(b,4-s,d-1,-l,-a,0 if x[1]else c+1,y+1);v=-v
  Z(b,x,p,t)
  if v>u:u=v;h=x
  if v>a:a=v
  if a>=l:
   if not x[1]and K[2*y]!=x:K[2*y+1]=K[2*y];K[2*y]=x
   break
 f=2 if u<=a0 else 1 if u>=l else 0;v=u
 if v>M-1000:v+=y
 elif v<-M+1000:v-=y
 if len(T)<400000:T[k]=(d,v,f,h)
 return u,h
def L(t):
 return"".join(S[q]for q in t)
def X(b,s,c):
 global n;m,_=W(b,s)
 if len(m)==1:return L(m[0][0])
 n=0;h=m[0];o=list(m)
 K[:]=[0]*128
 try:
  for d in range(1,13):
   q=[];a=-M-1
   for j,x in enumerate(o):
    p=b[x[0][0]];k=[b[t] for t in x[1]];Y(b,x)
    if j:
     v,_=F(b,4-s,d-1,-a-1,-a,0 if x[1]else c+1,1);v=-v
     if a<v<M+1:v,_=F(b,4-s,d-1,-M-1,-a,0 if x[1]else c+1,1);v=-v
    else:v,_=F(b,4-s,d-1,-M-1,M+1,0 if x[1]else c+1,1);v=-v
    Z(b,x,p,k);q.append((v,x))
    if v>a:a=v
   q.sort(key=lambda t:-t[0]);h=q[0][1];o=[x for _,x in q]
 except A:pass
 return L(h[0])
def p(t,y):
 try:
  with r.urlopen(r.Request(U+t,json.dumps(y).encode()))as z:return json.load(z)
 except E.HTTPError as e:sys.exit(e.code)
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[".bBwW".index(x)for x in t[0]];s=1 if t[1]=="b"else 3
  g=p("/move",{"game":g["game"],"move":X(b,s,int(t[2]))})
