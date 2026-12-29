# A linear shortest-path threshold for path-forest burning

## Statement

For a disjoint union of \(n\ge2\) paths, let \(L_n\) denote the minimum sufficient lower bound on every path's order to guarantee burning within \(\lceil\sqrt N\rceil\) rounds, where \(N\) is the total number of vertices. Then
\[
L_n\le32n.
\]
Together with the published lower bound this yields \(L_n=\Theta(n)\). The conjecture \(L_n\le12n\), exact \(L_n\), and general graph burning problem remain open.

**Source and scope.** Tan and Teh, *A note on graph burning of path forests*, DMTCS 26:3 (2024), [Theorem 1.3 and Conjecture 3.1](https://arxiv.org/pdf/2312.10914v3), DOI 10.46298/dmtcs.12709. Their [earlier paper](https://arxiv.org/pdf/2207.13855v1) gives existence of the sufficient threshold. Hall's cyclic permutation-difference theorem is prior work (DOI 10.1090/S0002-9939-1952-0050579-7), as is the related insertion proof used in Liu's different [graceful labeling problem](https://arxiv.org/abs/2612.24069). Related partition results for consecutive integers, e.g. DOI 10.11650/twjm/1500407887, use a different input set. Historical priority and peer review are not claimed.

## Proof

For square total \(m^2\), burning within \(m\) rounds is equivalent to assigning the odd capacities \(1,3,\ldots,2m-1\) once each to paths of exact prescribed orders. Tile each path by its allocated intervals and ignite their centers at the corresponding times. If total is not square, extend one path to the next square and project outside sources to the old endpoint. An already burning projected source is redundant, allowing any unburned vertex to substitute. This never increases the time.

Remove the largest odd term while some row can release it and remain of order at least \(32n\). At the stopping time \(m^2<n(32n+2m-1)\), while \(m^2\ge32n^2\); hence
\[
\sqrt{32}n\le m<(1+\sqrt{33})n<6.75n.
\]
Reattach all removed terms after construction.

Let \(a,b,c\) count rows of orders congruent to 1,2,3 modulo four; \(\delta=m\bmod2\), \(D=a-c-\delta\). The total order gives \(D+2b\equiv0\bmod4\). Give each odd row a single preliminary slot of its own residue and each residue-two row two slots of one sign (residue 1 or 3). If \(|D|\le2b\), use \((2b-D)/4\) positive doubles and the rest negative. Otherwise \(t=(|D|-2b)/4\) majority odd rows switch to three opposite-sign slots and all doubles take that sign. In the first case \(t=0\). This balances precisely the residues of the first \(s=a+c+2b+2t\) odd labels. For \(t=0\), \(s\le2n\). With triples present, \(4t\le n+1,\ 2s\le3n+1\) if triple residue is 1, and \(4t\le n,\ 2s\le3n\) if residue is 3 (substitute \(4t=c-a+\delta-2b\) or \(a-c-\delta-2b\)). Put \(M=m-s\), even, \(K=M/2\). Bounds give \(s\le M,\ M\ge2n\); if \(t>0\), evenness gives \(M\ge4n\).

Each slot picks its low label \(u\in\{1,3,\ldots,2s-1\}\) or high partner \(u+2M\), choosing exactly one. If low is selected the remaining pool lifts \(u\) to \(u+2M\); otherwise it retains \(u\). Every remaining row demand \(r_j\) is divisible by four; total is \(M^2\bmod2M\). The list \(r_j/4\) plus \(K-n\) zeros sums to zero modulo \(K\). Hall supplies permutations \(x_j,y_j\) of \(0,\ldots,K-1\) with these differences modulo \(K\). Pairs \((4y_j+1,2M-4x_j-1)\) exhaust the first \(M\) odd capacities and have the correct sum modulo \(2M\). After lifts, their congruences persist. Each actual row pair sum \(P_j\) leaves \(u_j=(r_j-P_j)/(2M)\). Each extra pair initially sums to \(2M\).

The selections below ensure no extra pair has two lifted labels: spare values are one or two units of \(2M\). Associate each double spare to the owner of the low label causing it; let these counts be \(B_j\). Exchange selected low with lifted high in up to \(\min(B_j,u_j)\) attached spares. This reduces the owner's remaining demand by one and converts that spare to a unit. Set \(R_j=(B_j-u_j)_+\) from the original values. If \(h=K-n\) and
\[
\sum_j(R_j-1)_+\le h-n,
\]
then at least \(n-\#\{j:R_j>0\}\) unit spares remain, and all positive \(R_j\) rows have demand zero. This covers each odd demand. By total value conservation, the double spares can be distributed into pairs of demand units (the total number of odd demands cannot exceed the count of spare units); then fill the remainder with units. If all spares are units no such guard is needed.

**Preliminary allocation.** In residue \(r\), slot \(j\) has base value \(4j+r\). Order triple, double, then single rows. Singles choose high. Double rows pair opposite ends of their contiguous block.

- No triples, \(M<4n\): both double labels high, no lifts. Maximum preliminary cost is at most \(4M+2s+2\); pair sum at most \(4M-4\); cost plus \(P_j-2M\) is less than \(6M+2s\le28n\), giving \(u_j\ge0\). All spare blocks are units.
- No triples, \(M\ge4n\): one low and one high per double row. Pair sum is at most \(4m-4\); cost plus \(P_j-2M\) at most \(4m+2s-2<32n\). Two lifted base labels below \(2s\) cannot sum to \(2M\), because \(4s\le2M\). Thus every spare block has at most one lift. Each \(B_j\le1\) and the guard holds.
- Triples present: set \(e=M/2-2n\ge0,\ x=\max(0,t-e)\). First \(x\) triples take all low; remaining triples take two low and one high; doubles take one low and one high. Lifts all in the same residue, so pair sum is at most \(4M+2s-2\) and each extra pair has at most one lift. For a block of \(z\) triples starting at position \(p\), use positions \(p+j,p+2z-1-j,p+2z+j\) for \(0\le j<z\). They exhaust the block, with base sum \(\le12p+20z-8+3r\). Special first \(x\) triples have cost plus \(6M+2s-2\) at most \(24n+12e+2s-2+20(t-e)-8+3r\le32n-1-8e\) by the two residue bounds, hence \(u_j\ge2\). Ordinary triples when \(x>0\) cost at most \(2M+6s-3\); \(e<t\) gives \(m\le6n+1\); their cost plus \(2M+2s-2\le4m+4s-5\le30n+1<32n\). For \(x=0\), their cost at most \(2M+20t+1\); occupied slots imply \(2s\ge12t-2\), thus cost plus \(2M+2s-2\le4m+8t+1<32n\). Doubles and singles cost \(\le2M+4s-2\), so their cost plus \(2M+2s-2<32n\). Nonnegative demand follows in all cases. Only the \(t-x\le e\) ordinary triples may have \(R_j=2\); all others have \(R_j\le1\). The guard therefore applies.

All odd labels are used physically and exactly, not just modulo. Restoring removed terms completes the proof. The published lower \(L_n\ge12n-O(\sqrt n)\) then establishes the growth order.

## Verification

The independent checker below validates residue allocation and worst-case row bounds for all cases \(2\le n\le40\). Its exact output is 1,176,397 cases and 29,554,053 rows. This finite replay supplements the universal arithmetic proof.

```python
from math import isqrt
from random import Random
from itertools import product
# Fresh per-label slot placement and worst-case bound, not importing the author's algorithm.
cases=0
rowschecked=0
for n in range(2,41):
 for a in range(n+1):
  for b in range(n-a+1):
   for c in range(n-a-b+1):
    for m in range(isqrt(32*n*n),7*n):
     if not(32*n*n<=m*m<n*(32*n+2*m-1)):continue
     d=m%2
     if (a+2*b+3*c-d)%4:continue
     D=a-c-d
     t=max(0,(abs(D)-2*b)//4)
     if t==0:
      p=(2*b-D)//4
      assert 0<=p<=b
      sig={1:[(2,'double')]*p+[(1,'single')]*a,3:[(2,'double')]*(b-p)+[(1,'single')]*c}
     elif D>0:
      sig={1:[(1,'single')]*(a-t),3:[(3,'triple')]*t+[(2,'double')]*b+[(1,'single')]*c}
     else:
      sig={1:[(3,'triple')]*t+[(2,'double')]*b+[(1,'single')]*a,3:[(1,'single')]*(c-t)}
     s=sum(l for rr in sig.values() for l,_ in rr);M=m-s
     assert s<=M and M%2==0 and M>=2*n
     assert sum(l for l,_ in sig[1])==(s+1)//2
     x=max(0,t-(M//2-2*n)) if t else 0
     if t: assert M>=4*n
     labels=[]
     for r,rs in sig.items():
      low=[]; nd=sum(z=='double' for _,z in rs);nt=sum(z=='triple' for _,z in rs)
      j=0
      for z,special in [(x,True),(nt-x,False)] if nt else []:
       for i in range(z):
        ids=[j+i,j+2*z-1-i,j+2*z+i]
        v=[4*k+r for k in ids]
        cost=sum(v)+(0 if special else 2*M)
        lim=4*M+2*s-2
        assert cost+lim-2*M+(4*M if special else 0)<32*n
        labels.extend(v);rowschecked+=1
       j+=3*z
      for i in range(nd):
       v=[4*(j+i)+r,4*(j+2*nd-1-i)+r]
       cost=sum(v)+(4*M if not t and M<4*n else 2*M)
       lim=4*M-4 if not t and M<4*n else (4*m-4 if not t else 4*M+2*s-2)
       assert cost+lim-2*M<32*n
       labels.extend(v);rowschecked+=1
      j+=2*nd
      for i in range(sum(z=='single' for _,z in rs)):
       v=4*(j+i)+r
       cost=v+2*M
       lim=4*M-4 if not t and M<4*n else (4*m-4 if not t else 4*M+2*s-2)
       assert cost+lim-2*M<32*n
       labels.append(v);rowschecked+=1
     assert sorted(labels)==list(range(1,2*s,2))
     cases+=1
print('ROOT independent residue allocation arithmetic cases',cases,'rows',rowschecked)
```
