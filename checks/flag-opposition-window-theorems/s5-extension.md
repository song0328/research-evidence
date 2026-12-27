# Flag opposition: third infinite window family and small routing bases

This supplement extends the earlier [two-family proof](README.md) for type {2,n−s}. Use exactly the B-changing cover-shift relaxation L_s(n) defined there. The statement is about the optimum of this relaxation, not integrality of its entire polytope or equality to adding every componentwise-shift inequality.

For s=4, the earlier large formula is supplemented by exact small values:
- n=8,9,10: alpha=L=210,560,1260, respectively.
- n>=11: alpha=L=5 C(n,6)+210 (earlier proof).

For s=5, all sizes n>=10:
- 10<=n<=15: alpha=L=C(n−5,2) C(n−1,4).
- n>=15: alpha=L=6 C(n,7)+6435.

The two formulas coincide at n=15, where the value is 45,045. The value at n=16 is 75,075.

## Prior results and scope

Metsch's [Erdos–Ko–Rado sets of flags of finite sets](https://arxiv.org/html/2105.06764v1) gives the standard independent constructions in Example 3.1 and the independence number in Theorem 1.1/Corollary 4.2 when 2+3b<=2n<4b. Consequently for s=4, n=9,10 and for s=5, n=11,12,13, the integer independence values are already consequences of prior work. The n=2s integer values follow from the earlier projection/Kneser case in Section 2. We credit these small independence values; the explicit routing certificates independently establish the optimum of the chosen cover-shift relaxation there. The exact large induction in Proposition 5.2 of Metsch requires an additional threshold and classification of previous maxima; the present proof needs neither classification nor all-s extrapolation. [Heering](https://arxiv.org/html/2506.20556v1), Lemmas 2.1, 2.11 and 2.12, supplies opposition and left-closure; his main theorem addresses type {1,n−3}. This supplement does not claim historical firstness, peer review, or all s.

## Finite exact routing certificates

Write A and C disjoint, |A|=2, |C|=s, B=complement(C). Opposite means C intersect C'=empty, A subset C', A' subset C. Use the earlier definition of one B-changing cover shift. A flag is bad if it has a sequence of these shifts ending at an opposite of itself. The verifier explicitly checks such paths for its excluded flags; everything not excluded remains in the routing problem, so it is unnecessary to assume a complete characterization of bad flags.

Let I be all flags whose C contains the final point T=n−1. This is an independent family and is closed under the cover shifts. Its size is C(n−s,2) C(n−1,s−1). Write z_g=1−x_g for g in I and x_f for f outside I. A shift outside I gives x_u<=x_v. A shift within I gives z_v<=z_u (reverse direction). An opposition from outside to inside gives x_u<=z_v. Considering all nonexcluded flags, assign each outside flag one unit of demand and each inside flag capacity one. A routing certificate consists of nonnegative integer weights on these directed inequalities, with each outside net outflow exactly one and each inside net inflow in [0,1]. Summing the weighted inequalities and telescoping gives sum outside x <= sum inside z, using z>=0. Therefore sum all x<=|I|. The family I attains equality.

The attached certificates contain literal bit-mask edges and integer weights for n=8,9,10 s4 and n=10,...,15 s5. The exact verifier checks flags, explicit bad chain paths, each shift/opposition row, positive integer weights and every flow/capacity balance. No trust in a numerical optimizer is required. At n=15,s=5 there are 55,104 exclusions; 42,471 weighted directed rows route 34,986 units into 45,045 slots. A single omitted row produces a rejected certificate. Earlier small cases are credited as above.

## Fractional threshold assignment at size 16

Write T=15. Let the left class consist of all nonbad flags with 0 in C. Split according to T in C. The first group has 20,020 flags, because choose the other three C points from the middle 14 and two A from the remaining 11. For each such left (A,C), pick t in C minus {0}, put A'={0,t}, and C'=A union E, where E is any three of the nine middle points not belonging to A or C. Use weight 1/840 for t=T, and 3/840 for each of the other three t, independently for each E choice. There are 84 E choices; outgoing weight is (1+3*3)*84/840=1. Every pair is an actual opposition and T is absent from C'. If t=T then any right target has 10*84 incoming choices of weight1/840; otherwise it has 10*28 incoming choices of weight3/840. Thus the right load is exactly one. The verifier enumerates all 6,726,720 edges and checks each of the 20,020 right loads equals 840/840.

The second left group, with T absent from C, has 7,133 nonbad flags. The attached literal matching saturates these into distinct opposite right flags with T in C'. In particular its target class is disjoint from the first target class. The verifier reconstructs the left set and checks all 7,133 genuine oppositions, exact coverage and no repeated right target; omission fails. Combining the two yields a fractional assignment from every nonbad 0-in-C flag with outgoing mass1 and incoming mass at most1 into 0-in-A flags.

## Transfer to every n

Use the earlier order-preserving window argument, now for fractional assignments. For n>=16 lift each size16 assignment over all 16-subsets containing coordinate0 and the seven-element support A union C. A global nonbad flag is nonbad in every such window because a local forbidden shift path lifts with omitted points passive in B throughout. The opposition relation also lifts without change. Each left flag occurs in M=C(n−7,9) windows; each receiving flag occurs in at most M. Average with factor 1/M. This retains outgoing mass one and incoming at most one, regardless of whether the local weights were integral.

Sum the resulting opposition inequalities to bound the sum of the two nonmiddle-zero classes by the total number of flags with 0 in A, namely 6 C(n−1,6). The passive-zero class projects to the n−1-point relaxation by deleting 0. The lower independent family is obtained from an old independent family with 0 passive by adding every flag with 0 in A, since every C now omits0. This supplies the same recurrence for alpha. Starting from 45,045 at n=15 gives alpha=L=6 C(n,7)+6435. There is no general all-s claim.

## Reproduce

Run `node verify-routing.mjs` in this folder with `small-routing-bases.json` and `s5-routing-and-window.json`. Expected all routing, matching, and fractional checks have zero errors, and all row- and match-omission negative controls are rejected. The verified seven-element support argument gives the infinite step independently of the finite program.

This proof was checked independently from the routing discovery and the supplied verifier: independently written enumeration and exact edge/shift and balance checks matched the supplied certificates. Solver time, historical firstness and controlled AI performance are not asserted.
