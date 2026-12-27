#!/usr/bin/env python3
"""Certified arithmetic for opaque, in-gamut, Cartesian OKLab gradient model."""
from fractions import Fraction as F
from math import factorial
import re,hashlib,sys
raw=open(sys.argv[1],'rb').read();assert hashlib.sha256(raw).hexdigest()=='5d1f0002f98471fa59bc53ec2bd2488ff3e4661d965f7fa665408218d63187cb'
palette={n:(F(L)/100,F(C),F(h)) for n,L,C,h in re.findall(r'--color-([\w-]+): oklch\(([0-9.]+)% ([0-9.]+) ([0-9.]+)\);',raw.decode())}
class I:
 def __init__(self,a,b=None):
  self.a=F(a);self.b=F(a if b is None else b);assert self.a<=self.b
 def __add__(self,o):
  o=iv(o);return I(self.a+o.a,self.b+o.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,o):return self+-iv(o)
 def __rsub__(self,o):return iv(o)+-self
 def __mul__(self,o):
  o=iv(o);z=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b];return I(min(z),max(z))
 __rmul__=__mul__
 def __truediv__(self,o):
  o=F(o);assert o>0;return I(self.a/o,self.b/o)
 def __repr__(self):return repr((float(self.a),float(self.b)))
def iv(x):return x if isinstance(x,I) else I(x)
# Rigorous Machin arctangent series for pi, then rational Taylor with
# Lagrange remainder and Lipschitz radius for angle uncertainty.
def atan1(q,n=30):
 x=F(1,q);s=sum((-1)**j*x**(2*j+1)/ (2*j+1) for j in range(n));e=x**(2*n+1)/(2*n+1)
 return I(min(s,s+(-1)**n*e),max(s,s+(-1)**n*e))
def roundI(x,N=10**24):
 return I(F((x.a*N).__floor__(),N),F((x.b*N).__ceil__(),N))
PI=roundI(16*atan1(5)-4*atan1(239))
def trig(x,kind):
 m=(x.a+x.b)/2;r=(x.b-x.a)/2
 if kind=='cos':s=sum((-1)**j*m**(2*j)/factorial(2*j) for j in range(14))
 else:s=sum((-1)**j*m**(2*j+1)/factorial(2*j+1) for j in range(14))
 e=abs(m)**28/factorial(28)+r
 return roundI(I(s-e,s+e))
# W3C CSS Color 4 2026-12-17 sample conversion matrices as exact listed constants.
M=[[F(x) for x in row] for row in [['1','.3963377773761749','.2158037573099136'],['1','-.1055613458156586','-.0638541728258133'],['1','-.0894841775298119','-1.2914855480194092']]]
N=[[F(x) for x in row] for row in [['1.2268798758459243','-.5578149944602171','.2813910456659647'],['-.0405757452148008','1.1122868032803170','-.0717110580655164'],['-.0763729366746601','-.4214933324022432','1.5869240198367816']]]
R=[[F(12831,3959),-F(329,214),-F(1974,3959)],[-F(851781,878810),F(1648619,878810),F(36519,878810)],[F(705,12673),-F(2585,12673),F(705,667)]]
K=[[sum(a*b for a,b in zip(row,col)) for col in zip(*N)] for row in R]
W=[F('.2126'),F('.7152'),F('.0722')]
H=[sum(W[i]*K[i][j] for i in range(3)) for j in range(3)]
from functools import lru_cache
@lru_cache(None)
def chrom(name):
 l,c,h=palette[name];h=(h+180)%360-180;theta=roundI(PI*h/180)
 return c*trig(theta,'cos'),c*trig(theta,'sin')
def lab(name,L=None):
 l,c,h=palette[name];a,b=chrom(name);return [iv(l if L is None else L),a,b]
def mv(A,v):return [sum(a*b for a,b in zip(row,v)) for row in A]
# each affine LMS component cube has Bernstein coeff (a^3,a^2 b,ab^2,b^3)
def bern(P,Q,A):
 p=mv(M,P);q=mv(M,Q)
 rows=zip(*[[a*a*a,a*a*b,a*b*b,b*b*b] for a,b in zip(p,q)])
 return list(zip(*(mv(A,co) for co in rows)))
def value(name,L,A):
 return bern(lab(name,L),lab(name,L),A)
def bounds(P,Q,A):
 return [(min(x.a for x in row),max(x.b for x in row)) for row in bern(P,Q,A)]
def splitcheck(name,a,b,A,sign,Ncells):
 for i in range(Ncells):
  x=a+(b-a)*F(i,Ncells);y=a+(b-a)*F(i+1,Ncells)
  l,h=bounds(lab(name,x),lab(name,y),A)[0]
  assert (h<0 if sign<0 else l>0),(name,i,l,h)


import json,copy
def lab2(name,L,C):
 l,c,h=palette[name];a,b=chrom(name)
 return [iv(L),a/c*C,b/c*C]
def rgbbox(name,l0,l1,c0,c1):
 # direct affine LMS interval then monotone cube; no search optimizer
 aa,bb=chrom(name);C0=palette[name][1];co=[row[1]*aa/C0+row[2]*bb/C0 for row in M]
 z=[]
 for t in co:
  v=[x*y for x in (c0,c1) for y in (t.a,t.b)]
  z.append((l0+min(v),l1+max(v)))
 cubes=[(a**3,b**3) for a,b in z]
 def dot(row):
  lo=hi=F(0)
  for a,(x,y) in zip(row,cubes):
   lo+=min(a*x,a*y);hi+=max(a*x,a*y)
  return lo,hi
 return [dot(row) for row in K],dot(H)
def checktree(name,D,tree):
 assert isinstance(tree,str) and len(tree)<=100000 and all(x in 'SDGY' for x in tree);i=0;counts={x:0 for x in 'SDGY'}
 l,c,h=palette[name]
 def rec(a,b,x,y,depth):
  nonlocal i
  assert i<len(tree) and depth<=100
  kind=tree[i];i+=1;counts[kind]+=1
  if kind=='D':
   dl=max(F(0),a-l,l-b);dc=max(F(0),x-c,c-y)
   assert dl**2+dc**2>=D**2;return
  if kind in 'GY':
   rgb,Y=rgbbox(name,a,b,x,y)
   if kind=='G':assert any(v<0 or u>1 for u,v in rgb)
   else:assert Y[0]>F(11,60)
   return
  assert kind=='S'
  if b-a>=y-x:
   m=(a+b)/2;rec(a,m,x,y,depth+1);rec(m,b,x,y,depth+1)
  else:
   m=(x+y)/2;rec(a,b,x,m,depth+1);rec(a,b,m,y,depth+1)
 rec(max(F(0),l-D),min(F(1),l+D),max(F(0),c-D),c+D,0)
 assert i==len(tree)
 return counts
def validpath(p,q):
 rgb=bounds(p,q,K);y=bounds(p,q,[H])[0]
 assert all(l>=0 and h<=1 for l,h in rgb) and y[1]<=F(11,60)
 return y[1]
def verify(packet,verbose=False):
 assert set(packet)=={'schema','cases'} and packet['schema']=='CA-OKLCH-JOINT-1' and len(packet['cases'])==2
 for j,case in enumerate(packet['cases']):
  assert set(case)=={'names','values','lower','upper','hard','tree'}
  names=case['names'];assert names==[['cyan-500','blue-500'],['indigo-600','pink-500']][j]
  vals=[tuple(map(F,x)) for x in case['values']];assert len(vals)==2 and all(0<=l<=1 and c>=0 for l,c in vals)
  D,U=F(case['lower']),F(case['upper']);assert 0<D<U and U-D<=F(2,10**6)
  h=case['hard'];assert h in (0,1)
  counts=checktree(names[h],D,case['tree'])
  costs=[(L-palette[name][0])**2+(C-palette[name][1])**2 for name,(L,C) in zip(names,vals)];assert max(costs)<=U**2
  p,q=[lab2(n,L,C) for n,(L,C) in zip(names,vals)]
  y=validpath(p,q)
  alpha=F('.983');margin=F('2.4')/F('1.055')/255
  assert alpha**3*y+margin<=F(11,60)
  py=validpath([alpha*x for x in p],[alpha*x for x in q])
  # independent direct interval recheck of scaled path; no optimization.
  assert py+margin<=F(11,60)
  if verbose:print('homogeneous guard alpha=.983 +1 code ratio lower',float(F(21,20)/(alpha**3*y+margin+F(1,20))))
  if verbose:print(names,'global bracket',str(D),str(U),'tree nodes',sum(counts.values()),counts,'max Y',float(y),'contrast lower',float(F(21,20)/(y+F(1,20))))
 # Adversarial control: individually feasible near-optimal Cyan and Blue
 # endpoints, but jointly invalid on explicit interior points.
 p=lab2('cyan-500',F('.55939416'),F('.09893330'))
 q=lab2('blue-500',F('.57713228'),F('.21856500'))
 validpath(p,p);validpath(q,q)
 t=F(3,4);z=[a*(1-t)+b*t for a,b in zip(p,q)]
 r=bounds(z,z,K);y=bounds(z,z,[H])[0];assert all(l>=0 and h<=1 for l,h in r) and y[0]>F(11,60)
 t=F(1,2);z2=[a*(1-t)+b*t for a,b in zip(p,q)];r2=bounds(z2,z2,K);assert r2[0][1]<0
 if verbose:print('separate feasible endpoints fail inside: t=.5 red upper',float(r2[0][1]),'t=.75 in-gamut Y lower',float(y[0]),'contrast upper',float(F(21,20)/(y[0]+F(1,20))))
packet=json.load(open(sys.argv[2]));verify(packet,True)
def reject(q):
 try:verify(q)
 except (AssertionError,ValueError,KeyError,TypeError,IndexError):return
 raise AssertionError('tamper accepted')
q=copy.deepcopy(packet);q['cases'][0]['tree']=q['cases'][0]['tree'][:-1];reject(q)
q=copy.deepcopy(packet);q['cases'][0]['tree']='D';reject(q)
q=copy.deepcopy(packet);q['cases'][1]['values'][1]=['.656','.241'];reject(q)
print('ALL_PASS 3 tamper controls rejected')
