"""Unicode 17.0.0 extended grapheme count. Optional argument: local UCD files in a flat folder."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import sys

def get(name,digest):
    if len(sys.argv)>=2:
        raw=(Path(sys.argv[1])/Path(name).name).read_bytes()
    else:
        with urlopen('https://www.unicode.org/Public/17.0.0/ucd/'+name,timeout=40) as r:
            raw=r.read()
    if sha256(raw).hexdigest()!=digest:
        raise ValueError(name)
    for line in raw.decode('utf8').splitlines():
        line=line.partition('#')[0].strip()
        if line:
            yield line

def table(name,digest,prop=None):
    out={}
    for line in get(name,digest):
        span,key,*other=map(str.strip,line.split(';'))
        if prop and key!=prop:
            continue
        ends=span.split('..')
        for n in range(int(ends[0],16),int(ends[-1],16)+1):
            out[n]=other[0] if other else key
    return out

g=table('auxiliary/GraphemeBreakProperty.txt','d6b51d1d2ae5c33b451b7ed994b48f1f4dc62b2272a5831e7fd418514a6bae89')
e=table('emoji/emoji-data.txt','2cb2bb9455cda83e8481541ecf5b6dfda66a3bb89efa3fa7c5297eccf607b72b','Extended_Pictographic')
i=table('DerivedCoreProperties.txt','24c7fed1195c482faaefd5c1e7eb821c5ee1fb6de07ecdbaa64b56a99da22c08','InCB')
def symbol(n):
    return g.get(n,'Other'),n in e,i.get(n)
alphabet={symbol(n) for n in range(0x110000) if not 0xd800<=n<=0xdfff}
assert len(alphabet)==18

start=('Control',0,0,False)
def step(state,token):
    a,emoji,indic,odd=state
    b,ep,incb=token
    ctrl=('Control','CR','LF')
    if a=='CR' and b=='LF': cut=False
    elif a in ctrl or b in ctrl: cut=True
    elif a=='L' and b in ('L','V','LV','LVT'): cut=False
    elif a in ('LV','V') and b in ('V','T'): cut=False
    elif a in ('LVT','T') and b=='T': cut=False
    elif b in ('Extend','ZWJ','SpacingMark') or a=='Prepend': cut=False
    elif indic==2 and incb=='Consonant': cut=False
    elif emoji==2 and ep: cut=False
    elif odd and b=='Regional_Indicator': cut=False
    else: cut=True
    em=1 if ep else (2 if b=='ZWJ' else int(b=='Extend')) if emoji==1 else 0
    ix=1 if incb=='Consonant' else (2 if indic and incb=='Linker' else indic if incb=='Extend' else 0)
    return (b,em,ix,b=='Regional_Indicator' and not odd),int(cut)

states=[start]
for s in states:
    for t in alphabet:
        nxt,_=step(s,t)
        if nxt not in states: states.append(nxt)

partition=dict.fromkeys(states,0)
while True:
    labels={}
    refined={}
    for s in states:
        key=tuple((partition[q],cost) for q,cost in (step(s,t) for t in alphabet))
        refined[s]=labels.setdefault(key,len(labels))
    if refined==partition: break
    partition=refined

reps=list(dict.fromkeys(partition.values()))
assert len(reps)==12
identity=tuple((q,0) for q in reps)
def single(t):
    m=[None]*len(reps)
    for s,j in partition.items():
        q,cost=step(s,t)
        m[j]=partition[q],cost-1
    return tuple(m)

def product(left,right):
    offset=right[left[0][0]][1]
    return tuple((right[q][0],w+right[q][1]-offset) for q,w in left),offset

letters={t:single(t) for t in alphabet}
signatures=[identity]
seen={identity}
for a in signatures:
    for b in letters.values():
        ab,_=product(a,b)
        if ab not in seen:
            seen.add(ab)
            signatures.append(ab)
assert len(seen)==167
corrections=set()
for a in signatures:
    for b in signatures:
        ab,delta=product(a,b)
        assert ab in seen
        corrections.add(delta)
assert corrections=={-2,-1,0}
print(len(reps),'states',len(seen),'classes',len(seen)**2,'products',sorted(corrections))

def merge(a,b):
    code,delta=product(a[1],b[1])
    return (a[0]+b[0]+delta,code)

def summarize(seq):
    acc=(0,identity)
    for t in seq:
        acc=merge(acc,(1,letters[t]))
    return acc

tests=splits=0
for line in get('auxiliary/GraphemeBreakTest.txt','e2d134d2c52919bace503ebb6a551c1855fe1a1faec18478c78fff254a1793ec'):
    parts=line.split()
    seq=[symbol(int(x,16)) for x in parts[1::2]]
    s=start
    for t,mark in zip(seq,parts[::2]):
        s,cut=step(s,t)
        assert cut==(mark=='÷')
    expected=summarize(seq)
    assert expected[0]==parts.count('÷')-1
    for j in range(len(seq)+1):
        assert merge(summarize(seq[:j]),summarize(seq[j:]))==expected
        splits+=1
    tests+=1
assert tests==766
print(tests,'official cases and',splits,'two-piece reconstructions')
if len(sys.argv)==3:
    print('grapheme count',summarize(map(symbol,map(ord,sys.argv[2])))[0])
