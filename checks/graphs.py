"""Finite cut audit and a family of simultaneous domination failures."""
from itertools import combinations

# Petersen graph as disjoint pairs of elements from a five-element set.
V = list(map(set,combinations(range(5),2)))
edges=[(i,j) for i,j in combinations(range(10),2) if not V[i]&V[j]]
assert len(edges)==15
stable=0
escape=[]
for mask in range(512):
    crossings=[(i,j) for i,j in edges if (mask>>i ^ mask>>j)&1]
    degree=[sum(i in pair for pair in crossings) for i in range(10)]
    if min(degree)>=2:
        stable+=1
        assert all(degree[i]+degree[j]>=5 for i,j in crossings)
    for i,j in crossings:
        if degree[i]==degree[j]==1 and min(degree[k] for k in range(10) if k not in (i,j))>=1:
            escape.append((mask,i,j))
assert escape
print('Min crossing degree two',stable,'sharp example',escape[0],V)

for k in range(1,13):
    # k disjoint edges with an extra vertex adjacent to all starts
    neighbors=[{i,i+k,2*k} for i in range(k)]+[{i,i+k} for i in range(k)]+[set(range(k))|{2*k}]
    for subset in range(1<<k):
        covered=set().union(*(neighbors[i+k*((subset>>i)&1)] for i in range(k)))
        assert len(covered)==2*k+(subset!=(1<<k)-1)
print('Domination examples verified up to 12 moves')
