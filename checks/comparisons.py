"""Two version-sensitive comparisons. Only read pinned upstream data as text."""
from itertools import combinations
from statistics import mean,variance
from decimal import Decimal as D, getcontext
from hashlib import sha256
from urllib.request import urlopen
import re, sys
from pathlib import Path

getcontext().prec=45

def fetch(url,digest):
    if len(sys.argv)==2 and url.endswith("Pontius.dat"):
        data=Path(sys.argv[1]).read_bytes()
    else:
        with urlopen(url,timeout=30) as response:
            data=response.read()
    if sha256(data).hexdigest()!=digest: raise ValueError(url)
    return data.decode()

def colors(path,digest):
    text=fetch('https://raw.githubusercontent.com/tailwindlabs/tailwindcss/'+path,digest)
    def linear(x):
        u=D(int(x,16))/255
        return u/D('12.92') if u<=D('0.04045') else ((u+D('.055'))/D('1.055'))**D('2.4')
    weights=[2126,7152,722]
    luminance={}
    for hue in 'gray red orange yellow green teal blue indigo purple pink'.split():
        chunk=re.search(r'\b'+hue+r':\s*{([^}]+)}',text).group(1)
        for n,rgb in re.findall(r"\b([1-9]00):\s*'#([0-9a-fA-F]{6})'",chunk):
            luminance[hue,n]=sum(w*linear(x) for w,x in zip(weights,re.findall('..',rgb)))/10000+D('.05')
    assert len(luminance)==90
    return luminance

def ok(a,b):
    x,y=sorted((a,b))
    assert abs(y/x-D('4.5'))>D('1e-10')
    return 2*y>=9*x

old=colors('v1.9.6/stubs/defaultConfig.stub.js','a68b99c309ae042c9d2c1e6e1cc4e817d7aa7ceaa58c48f6eafea670ca587b2e')
new=colors('v3.4.17/src/public/colors.js','28907aa147f4ca19fb3c07bd21e88aac459df8a533e629530eb8b384bcae760d')
mixed={(a,b) for a,b in combinations(sorted(old),2)
       if ok(old[a],new[b]) and ok(new[a],old[b])}
old,new=({(a,b) for a,b in mixed if ok(table[a],table[b])} for table in (old,new))
assert (len(old),len(new),len(old-new),len(new-old))==(706,712,0,6)
print('Pairs lost going backwards',sorted(new-old))

data=fetch('https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Pontius.dat',
           'de60baa5dc66fd804f9316f895bc5aa2b8f791c09d1ecc1ec39f8b199b8c15c7')
pairs=[list(map(D,row.split())) for row in data.strip().splitlines()[-40:]]
a,x=zip(*pairs[:20])
b,y=zip(*pairs[20:])
assert x==y and all(u<v for col in (x,a,b) for u,v in zip(col,col[1:]))
def twice_se(second):
    return 2*(variance([v-u for u,v in zip(a,second)])/20).sqrt()
def exchange(j):
    return b[:j]+(b[j+1],b[j])+b[j+2:]
gap=mean(b)-mean(a)
best=twice_se(b)
runner=min(twice_se(exchange(j)) for j in range(19))
independent=2*((variance(a)+variance(b))/20).sqrt()
assert best<gap==D('0.0001435')<min(runner,independent)
print('mean change, 2SE paired, runner-up, unpaired',gap,best,runner,independent)
