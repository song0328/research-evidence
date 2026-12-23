"""Verify strict pairwise negative edge covariance on complete graphs K5 to K10.
Exact integer coefficient test, using the color-partition form in clusters.md.
"""
from collections import Counter, defaultdict
from math import comb


def types(n):
    stats = Counter()
    sizes = [0]*n
    colors = [0]*n
    def put(i, blocks, inside):
        if i==n:
            edge = colors[0]==colors[1]
            near = colors[0]==colors[2]
            far = colors[2]==colors[3]
            stats[blocks,inside,edge,near,far] += 1
            return
        for b in range(blocks+1):
            colors[i]=b
            sizes[b]+=1
            put(i+1,max(blocks,b+1),inside+sizes[b]-1)
            sizes[b]-=1
    put(0,0,0)
    return stats


def times(a,b):
    c=defaultdict(int)
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            c[i+k,j+l]+=v*w
    return {key:v for key,v in c.items() if v}


def verify(n):
    fall=[{(0,0):1}]
    for i in range(n):
        fall.append(times(fall[-1],{(0,1):1,(0,0):-i}))
    z,s,h,d = [defaultdict(int) for _ in range(4)]
    stats=types(n)
    for (r,m,a,b,c),mult in stats.items():
        for i in range(m+1):
            for (_,j),v in fall[r].items():
                t=mult*v*comb(m,i)
                z[i,j]+=t
                if a:
                    s[i,j]+=t
                    if b: h[i,j]+=t
                    if c: d[i,j]+=t
    for kind,pair in [('adjacent',h),('disjoint',d)]:
        diff=defaultdict(int,times(s,s))
        for key,v in times(z,pair).items():
            diff[key]-=v
        positive=defaultdict(int)
        for (i,j),v in diff.items():
            for k in range(2*n-j+1):
                positive[i,j+k]+=v*comb(2*n-j,k)
        assert min(positive.values())>=0 and max(positive.values())>0
        print(n,kind,'partitions',sum(stats.values()),'positive coefficients',sum(v>0 for v in positive.values()))


if __name__=='__main__':
    for n in range(5,11):
        verify(n)
