"""QR format labels. Each of 15 positions occurs twice. No module may be read twice.
Error budget is over read outcomes, not over labels. No payload or image processing.
"""
from functools import lru_cache
from itertools import combinations
from math import comb


def encode(x):
    remainder=x<<10
    for i in range(14,9,-1):
        if remainder>>i & 1:
            remainder ^= 0x537<<(i-10)
    return (x<<10)^remainder^0x5412


words=[encode(i) for i in range(32)]
# Affine format map: 31 nonzero differences suffice for all pairs.
diffs={a^b for a,b in combinations(words,2)}
assert len(diffs)==31 and min(w.bit_count() for w in diffs)==7


def fixed(length, errors):
    # A multiset of queried coordinates is two subsets B contained in A.
    # Count once, twice or zero for each position.
    for size in range(min(15,length),(length+1)//2-1,-1):
        for indices in combinations(range(15),size):
            a=sum(1<<i for i in indices)
            weak=[(d,2*errors+1-(d&a).bit_count()) for d in diffs if (d&a).bit_count()<=2*errors]
            if any(needed>min(length-size,(d&a).bit_count()) for d,needed in weak):
                continue
            for twice in combinations(indices,length-size):
                b=sum(1<<i for i in twice)
                if all((d&b).bit_count()>=needed for d,needed in weak):
                    return indices,twice
    return None


@lru_cache(None)
def suffix(state,available,budget):
    if len(state)<=1:
        return True
    if budget==0 or sum(sum(comb(budget,j) for j in range(min(e,budget)+1)) for _,e in state)>2**budget:
        return False
    for bit,copies in enumerate(available):
        if copies==0:
            continue
        rest=list(available)
        rest[bit]-=1
        def remaining(answer):
            for label,e in state:
                loss=((words[label]>>bit)&1)^answer
                if e>=loss:
                    yield label,e-loss
        if all(suffix(tuple(remaining(a)),tuple(rest),budget-1) for a in [0,1]):
            return True
    return False


if __name__=='__main__':
    for errors,k in [(1,9),(2,13)]:
        witness=fixed(k,errors)
        assert witness and fixed(k-1,errors) is None
        print('fixed',errors,k,witness)
    # A depth-11 tree has at most 2048 leaves after padding early exits.
    assert 32*(1+11+comb(11,2))>2**11
    for prefix in range(512):
        state=tuple((j,2-((w&511)^prefix).bit_count()) for j,w in enumerate(words)
                    if ((w&511)^prefix).bit_count()<=2)
        assert suffix(state,(1,)*9+(2,)*6,3)
    print('adaptive, two errors: 12. Every nine-bit prefix checked.')
