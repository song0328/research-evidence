"""Small exact checks. Read finite.md for assumptions and proofs."""
from datetime import date, timedelta
from itertools import combinations, permutations
from fractions import Fraction as F
from collections import Counter
from unicodedata import normalize
from math import factorial


def q6():
    # Vertex labels use six bits. Force simultaneously, including duplicate targets once.
    blue={v for v in range(64) if (0x69a9d5a8716612e7 >> v) & 1}
    assert len(blue)==32
    counts=[]
    while len(blue)<64:
        targets=set()
        for v in blue:
            white={v^(1<<k) for k in range(6)} - blue
            if len(white)==1:
                targets.update(white)
        assert targets
        counts.append(len(targets))
        blue.update(targets)
    assert counts==[1]*12+[4,4,4,5,3]
    print('Q6',len(counts),counts)


def csn():
    words=['0000000000','0012345678','0104683275','1007368425','2840306175']
    def diffs(a,b):
        return {(int(x)-int(y))%9 for x,y in zip(a,b)}
    assert all(len(diffs(a,b))==9 for a,b in combinations(words,2))
    eligible=[(0,)+p for p in permutations(range(1,9)) if len(diffs((0,)+p,range(9)))==9]
    assert len(eligible)==225
    assert not any(len(diffs(a,b))==9 for a,b in combinations(eligible,2))
    print('CSN',factorial(8),len(eligible),10)


def calendar():
    days=Counter()
    for n in range((date(2400,1,1)-date(2000,1,1)).days):
        current=date(2000,1,1)+timedelta(days=n)
        days[(current.weekday()==4)+(current.day==13)]+=1
    assert (days[2],days[1]+days[2],days[1]+2*days[2])==(688,24983,25671)
    print('Calendar',days)


def photomask():
    x=(76,329,889)
    for y,expected in [((76,375,930),27025),((99,353,889),6632)]:
        def line(t):
            return y[0]+F((t-x[0])*(y[2]-y[0]),x[2]-x[0])
        offset=(y[1]-line(x[1]))/2
        radius=max(abs(line(a)+offset-b) for a,b in zip(x,y))/100
        assert radius==F(expected,162600)
        print('Photomask',radius,float(radius))


def hangul():
    def syllable(l,v,t):
        return chr(0xac00+(21*l+v)*28+t)
    seen=0
    for l in range(19):
        for v in range(21):
            for t in range(28):
                original=syllable(l,v,t)
                expected=chr(0x1100+l)+chr(0x1161+v)+(chr(0x11a7+t) if t else '')
                assert normalize('NFD',original)==expected
                assert normalize('NFC',expected)==original
                seen+=1
    assert seen==11172
    # An involution at a single context models a faulty encoder and inverse.
    swap=lambda l,v,t:53-t if (l,v)==(18,20) and t in (26,27) else t
    errors=[]
    for l in range(19):
        for v in range(21):
            for t in range(28):
                bad=swap(l,v,t)
                assert swap(l,v,bad)==t
                if t!=bad:errors.append(syllable(l,v,t))
    assert len(errors)==2
    print('Hangul',seen,'hidden in faulty round trip',len(errors))


def carousel():
    steps=set(range(1,11))
    triples=[set(c) for c in combinations(steps,3) if 7 in c and all(i%3==1 for i in c)]
    assert len(triples)==3 and all(sum(steps-t)%7 for t in triples)
    print('Carousel 21, complementary sums',sorted(sum(steps-t) for t in triples))


if __name__=='__main__':
    for check in [q6,csn,calendar,photomask,hangul,carousel]:
        check()
