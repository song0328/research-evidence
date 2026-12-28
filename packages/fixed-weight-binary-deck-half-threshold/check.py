"""Exact independent arithmetic/finite controls, not exhaustive deck proof."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random
from math import comb
from collections import Counter
r = Random(2221229)

def vp(x, p):
    x = Q(x)
    if not x: return float('inf')
    n, d = abs(x.numerator), x.denominator
    v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v

def coeff(roots):
    x,y,z=roots
    assert x+y+z==0
    a=x*y+x*z+y*z
    b=-x*y*z
    D=-4*a**3-27*b**2
    assert D==(x-y)**2*(x-z)**2*(y-z)**2
    return a,b,D

def reembed(roots,p):
    a,b,D=coeff(roots)
    vs=sorted(vp(x-y,p) for x,y in combinations(roots,2))
    h=min(Q(vp(a,p),2) if a else float('inf'),Q(vp(b,p),3) if b else float('inf'))
    assert vs[:2]==[h,h]
    H=Q(vp(D,p),2)-2*h
    assert H==vs[2]
    assert h.denominator==H.denominator==1
    h,H=int(h),int(H)
    if h==H:
        f=lambda z:z
        val=h
    else:
        f=lambda z:2*a*z*z-3*b*z
        val=3*h+H
    assert all(vp(f(x)-f(y),p)==val for x,y in combinations(roots,2))
    return h,H,val

counts=Counter()
for p in (5,7,11,13,17,31,97):
    for _ in range(2000):
        x,y=(Q(r.randrange(-300,301))*Q(p)**r.randrange(-7,8) for i in range(2))
        roots=x,y,-x-y
        if len(set(roots))!=3: continue
        h,H,val=reembed(roots,p)
        counts['random triples']+=1
        counts['equal gaps' if h==H else 'clustered gaps']+=1
    for h in range(-8,9):
        for H in range(h+1,h+10):
            for _ in range(4):
                m=Q(r.choice([i for i in range(1,31) if i%p]))*Q(p)**h
                e=Q(r.choice([i for i in range(1,31) if i%p]))*Q(p)**H
                assert reembed((m+e,m-e,-2*m),p)==(h,H,3*h+H)
                counts['forced cluster']+=1
    for h in range(-8,9):
        reembed((Q(0),Q(p)**h,-Q(p)**h),p); counts['b=0']+=1
print('cubic difference controls:',dict(counts))

def add(a,b):
    out=[Q(0)]*max(len(a),len(b))
    for i,v in enumerate(a):out[i]+=v
    for i,v in enumerate(b):out[i]+=v
    while len(out)>1 and out[-1]==0:out.pop()
    return out
def scale(a,b):return [x*b for x in a]
def mul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):out[i+j]+=v*w
    return add(out,[])
def evalp(a,t):
    out=Q(0)
    for x in reversed(a):out=out*t+x
    return out
def gv(a,p):
    return min((vp(x,p) for x in a if x),default=float('inf'))

checks=0; polys=0; skipped=0; degree_four=0
for p in (5,7,11,17,31,97):
    for _ in range(300):
        X=[Q(r.randrange(-100,101))*Q(p)**r.randrange(-4,5) for i in range(2)]
        Y=[Q(r.randrange(-100,101))*Q(p)**r.randrange(-4,5) for i in range(2)]
        Z=scale(add(X,Y),-1)
        a=add(add(mul(X,Y),mul(X,Z)),mul(Y,Z))
        b=scale(mul(mul(X,Y),Z),-1)
        D=add(scale(mul(mul(a,a),a),-4),scale(mul(b,b),-27))
        if not any(D):skipped+=1;continue
        polys+=1
        v=[gv(P,p) for P in (a,b,D)]
        bad={t for t in range(p) if any(v[j]!=float('inf') and vp(evalp(P,t),p)>v[j] for j,P in enumerate((a,b,D)))}
        assert len(bad)<=11
        regime=None
        for t in range(-p,2*p):
            if t%p in bad:continue
            v_actual=[vp(evalp(P,t),p) for P in (a,b,D)]
            assert v_actual==v
            roots=tuple(evalp(P,t) for P in (X,Y,Z))
            h,H,val=reembed(roots,p)
            if regime is None:regime=(h,H,val)
            assert regime==(h,H,val)
            # Direct comparison to the polynomial observation (not R).
            if H>h:
                for u,w in combinations(roots,2):
                    f=lambda z:2*evalp(a,t)*z*z-3*evalp(b,t)*z
                    assert vp(f(u)-f(w),p)==val
                degree_four+=1
            checks+=1
print('primitive polynomial specialization:',polys,'polynomials;',checks,'good integer nodes;',degree_four,'degree-four observations;',skipped,'identically repeated cubics skipped')

# Independent exact primitive-form quadratic controls, including arbitrary
# rational coefficient valuations and roots with a pole. Build A(t)(z-X)(z-Y).
checks=0
for p in (5,7,11,17,31):
    for _ in range(300):
        A=[Q(r.randrange(-20,21))*Q(p)**r.randrange(-5,6) for i in range(2)]
        if not any(A):continue
        X=[Q(r.randrange(-20,21))*Q(p)**r.randrange(-5,6)]
        Y=[Q(r.randrange(-20,21))*Q(p)**r.randrange(-5,6)]
        if X==Y:continue
        B=scale(mul(A,add(X,Y)),-1);C=mul(A,mul(X,Y))
        N=add(mul(B,B),scale(mul(A,C),-4))
        av,nv=gv(A,p),gv(N,p)
        assert nv!=float('inf')
        good=[t for t in range(p) if vp(evalp(A,t),p)==av and vp(evalp(N,t),p)==nv]
        assert p-len(good)<=5
        for t in good:
            assert vp(evalp(Y,t)-evalp(X,t),p)==Q(nv,2)-av
            checks+=1
print('quadratic normalization and pole controls:',checks)

# Exhaustive matching controls on bounded integer sets. p,q need not be prime
# for the combinatorial inequality, so test all qualifying offsets.
tests=0
for s in range(2,13):
    for mask in range(1,1<<s):
        T=[t for t in range(1,s+1) if (mask>>(t-1))&1]
        D=sum(t if 2*t>s else -t for t in T)
        for p in range(s//2+1,s):
            cp=Counter(t%p for t in T);u=sum(c==1 for c in cp.values());m=sum(c==2 for c in cp.values())
            ep=sum(t if 2*t>s else -t for t in T if cp[t%p]==1)
            assert D==m*p+ep and len(T)==u+2*m
            assert m>=len(T)-p
            for q in range(p+1,s+1):
                cq=Counter(t%q for t in T);v=sum(c==1 for c in cq.values())
                assert len(T)*(q-p)<=3*s*(u+v)
                tests+=1
print('matching inequality finite exact controls:',tests)

# Exact binomial identity, derived independently by directly enumerating actual
# subsequences ending in one. No collision search.
decktests=0
for n in range(1,10):
    for bits in product((0,1),repeat=n):
        counts=Counter()
        for l in range(1,min(5,n)+1):
            for idx in combinations(range(n),l):
                if bits[idx[-1]]==1:
                    j=sum(bits[i] for i in idx[:-1]);counts[(l-1-j,j)]+=1
        X=[sum(1-bits[j] for j in range(i)) for i,x in enumerate(bits) if x]
        for r0 in range(min(5,n)):
            for j in range(min(5,n)-r0):
                assert counts[(r0,j)]==sum(comb(x,r0)*comb(i,j) for i,x in enumerate(X))
                decktests+=1
print('direct deck-to-binomial controls:',decktests)

# Negative controls: dropping p>3 invalidates the predicted valuations.
roots=(Q(10),Q(-8),Q(-2));a,b,D=coeff(roots)
f=lambda x:2*a*x*x-3*b*x
assert a==-84 and b==-160
actual=sorted(vp(x-y,3) for x,y in combinations(roots,2))
fv=sorted(vp(f(x)-f(y),3) for x,y in combinations(roots,2))
assert actual==[1,1,2] and vp(a,3)==1 and fv!=[5,5,5]
print('p=3 negative:',actual,fv,'expected from false extension',[5]*3)
assert len(set(t%5 for t in [1,6,11]))==1
assert all(c==2 for c in Counter(t%5 for t in [1,2,6,7]).values())
print('bounded-range and singleton negative controls passed')

# Exhibit finite theorem's gates for one explicit substantial size, using
# elementary primality trial division, not an asymptotic-only assertion.
def prime(n):return n>=2 and all(n%d for d in range(2,int(n**.5)+1))
k,s=2000,3500
primes=[p for p in range(s//2+1,k-14) if prime(p)]
p,q=primes[0],primes[-1]
assert 2*k-5>=s and k-s/2>14 and (q-p)*k>66*s and q<k-14
print('finite criterion witness k,s,p,q:',k,s,p,q)
