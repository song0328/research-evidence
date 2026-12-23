from itertools import combinations_with_replacement, product
from functools import lru_cache
from math import comb

def count(n,k):
    rows=list(range(1,1<<n))
    ds=[d for d in product((-1,0,1),repeat=n)
        if next((v for v in d if v),0)==1]
    kept=[]; missed=[0]*len(ds)
    for j,r in enumerate(rows):
        t=0
        for i,d in enumerate(ds):
            if not sum(d[h] for h in range(n) if r>>h&1):
                t|=1<<i
                missed[i]|=1<<j
        kept.append(t)
    all_rows=(1<<len(rows))-1
    @lru_cache(None)
    def repairable(collisions):
        forbidden=0
        while collisions and forbidden!=all_rows:
            b=collisions&-collisions
            forbidden|=missed[b.bit_length()-1]
            collisions^=b
        return forbidden!=all_rows
    good=0
    for rs in combinations_with_replacement(kept,k):
        collisions=rs[0]
        for mask in rs[1:]: collisions&=mask
        good+=repairable(collisions)
    return comb(len(rows)+k-1,k),good,repairable.cache_info().currsize

for n,k,tot,want in [(4,2,120,30),(5,3,5456,2520),(6,4,720720,439740)]:
    got=count(n,k)
    assert got[:2]==(tot,want),got
    print(n,k,*got)
