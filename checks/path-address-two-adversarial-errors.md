# Exact adaptive address query complexity with two adversarial answer errors and a path menu

Date: 2026-12-27. Scoped mathematical result; historical priority not established.

## Model and theorem

For every integer k >= 1 let the input be k selector bits x followed by 2^k arbitrary data bits y in lexicographic address order. The desired output is y[x]. An adaptive deterministic algorithm may ask for any individual bit or the XOR of two consecutive bits in this fixed full path. Each query occurrence costs one; repetitions are allowed. An adversary may flip at most two answers overall. The exact minimum worst-case query count in this particular menu is **2k+6**. No claim is made for arbitrary parity queries, randomized error, physical sensing, or historical priority.

## Lower bound

Take a truthful input with a nonzero address a and y[a]=0, all other data bits 1. Any nonzero selector perturbation changes the desired output. Therefore along a truthful terminal transcript every nonempty interval of flipped selectors must change at least three actual answers (otherwise the opposite input can reproduce it with at most two lies). Restrict each query row to selectors; write c_i for singleton multiplicities (including the selector-data boundary row restricted to its selector endpoint) and p_i for adjacent-selector pair multiplicities; p_0=p_k=0. Every interval [l,r] must satisfy sum(c_i,l<=i<=r)+p_(l-1)+p_r >= 3.

Let s_0=0 and for r=1,...,k set L_r=c_r+s_(r-1), s_r=min(L_r,p_r). Induction shows L_r is the minimum weight of intervals ending at r before adding the right pair multiplicity; hence L_r+p_r>=3. Consequently c_r+p_r+s_(r-1)-s_r=max(L_r,p_r)>=2 for r<k and >=3 for r=k. Summing and using s_k=0 forces at least 2k+1 selector-involving query occurrences. Flipping just y[a] also changes the output, and needs at least three incident occurrences. These are disjoint from the selector-involving rows since a is nonzero (not the first data position). Thus every truthful terminal transcript on this input has length at least L0=2k+4.

After L0-1 truthful answers, an opposite-output candidate must still exist with at most two lies used, while the true input has used zero lies. For the next two adaptive queries answer truthfully according to that opposite candidate; it spends no additional lies and the true input spends at most two. Both remain feasible after these two observations. A third further observation is necessary, proving 2k+6. This handles arbitrary ordering, early data probes, and permitted boundary queries.

## Upper bound

Use a fixed selector code: query each selector coordinate once, query each endpoint one extra time (for k=1 this gives three readings of the sole bit), and query each adjacent selector XOR once. This costs 2k+1. For nonempty difference support S on the selector path the Hamming distance is |S|+2 times the number of connected intervals of S. The endpoint repetitions supply exactly the missing outside boundary contributions. In particular the minimum distance is three.

Consider all selector codewords at distance at most two from the received string. Any two differ by a singleton or by one adjacent pair, because their distance is at most four. Fix one feasible word. Among the relative supports there is at most one adjacent pair: two distinct adjacent pairs have symmetric difference either two nonadjacent positions or four positions. Two relative singleton supports must themselves be adjacent. No singleton outside an existing relative adjacent pair is possible. Thus all feasible words vary on at most two adjacent positions.

If distance zero is attained, the selector is unique, with no errors used: read its data bit five times. Otherwise at most one candidate A can have distance one. If A exists, all other candidates have distance two and differ from A in a singleton (distance at most three). There are at most two such singleton positions and they are adjacent. Ask the corresponding singleton or the adjacent XOR; if no other candidate exists directly read the selected bit three times. The separating answer matching A rules all other candidates out and leaves A with at most one error, so three data readings suffice. The opposite answer leaves only candidates that have spent both errors, including A if it survives. Determine the selector by reading the at most two varying coordinates, and query the selected data bit once. If no distance-one candidate exists, all candidates have already spent both errors; use the same exact-coordinate procedure. The worst additional cost is five, giving 2k+6.

To generate the candidate list in polynomial time, enumerate support changes of size zero, one or two from the k systematic received selector bits and retain the encodings within radius two. The proof does not rely on a finite sweep.

## Reproducible finite checks

The following independent finite check groups the actual received strings from every possible selector and every 0/1/2 error placement. It checks the needed geometry and separating row, rather than enumerating possible data arrays. The analytic lower bound holds for all k; this code checks the upper decoder interfaces for k=1,...,8.

```python
from itertools import combinations
for k in range(1,9):
    rows = [1<<i for i in range(k)] + [1,1<<(k-1)] + [(3<<i) for i in range(k-1)]
    enc = lambda a: sum(((a&r).bit_count()%2)<<i for i,r in enumerate(rows))
    masks = [sum(1<<i for i in I) for s in range(3) for I in combinations(range(len(rows)),s)]
    buckets={}
    for a in range(1<<k):
        c=enc(a)
        for e in masks: buckets.setdefault(c^e,[]).append((a,e.bit_count()))
    for r, candidates in buckets.items():
        base=candidates[0][0]; var=0
        assert all((enc(a)^r).bit_count()==d for a,d in candidates)
        for a,d in candidates: var |= a^base
        assert var.bit_count()<=2
        assert var.bit_count()!=2 or (var&(var<<1))!=0
        Z=[a for a,d in candidates if d==0]
        A=[a for a,d in candidates if d==1]
        assert not Z or len(candidates)==1
        assert len(A)<=1
        if A and len(candidates)>1:
            assert any(all((q&(A[0]^b)).bit_count()%2 for b,d in candidates if b!=A[0]) for q in rows)
    print(k,len(buckets),max(map(len,buckets.values())))
```

Expected rows: (1,8,2), (2,32,3), (3,128,3), (4,448,3), (5,1408,3), (6,4096,3), (7,11264,3), (8,29696,3). The proof only needs at most two varying adjacent coordinates.

## Related work and scope

The ordinary address function has a noiseless depth k+1 decision tree; see the address function example in *Towards Optimal Separations between Quantum and Randomized Query Complexities* (https://www.cs.ucf.edu/courses/cot6410/Spring2021/SampleTopics/Quantum/CLAIMED_Thomas_RandomizedQueryComplexities.pdf#page=10). Classical adaptive search with adversarial errors permits much broader yes/no questions. See *List Decoding Bounds for Binary Codes with Noiseless Feedback*, ITCS 2025, section 1.2.1, https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/html/LIPIcs.ITCS.2025.60/LIPIcs.ITCS.2025.60.html, which discusses Rényi-Ulam search, earlier fixed-lie strategies, and feedback codes. Those models do not by themselves establish this exact worst-case count for computing one data bit under the specified restricted full-path menu. A targeted prior-work check did not locate the identical scoped theorem; priority and peer review remain unconfirmed.
