# Collatz reverse-residue states and an exact initial-run restriction

This scoped finite arithmetic check uses the classical accelerated Collatz affine map T^k(n)=(3^q n+C)/2^k (see [Rozier and Terracol, §1](https://arxiv.org/html/2502.00948v4) for the coefficient and actual-descent distinction). Other exact parity and first-crossing methods precede this work; no firstness or general convergence is asserted.

## Anchored reverse-residue state

For the 49-step middle word (32 odds) of the natural 63 first-coefficient-fall trajectory, fix the initial bit and final four bits as well as middle masks [8:16]=11011101 and [33:43]=1110011110 (zero-based half-open). Enforce 3^(q+1)>=2^(j+1) at each middle prefix length j. Bound exact affine contribution with a forward DP in (position,q) by extending C→C for even, 3C+2^j for odd; include fixed bits and count feasibility. Keeping C mod243 in addition gives a finite exact forward residue set. Reverse from the suffix with state (j,r,c), where r is processed odds and c the suffix contribution mod243. A new odd contributes the corresponding power of 2 times 3^r. Stop after five odds: all earlier contributions contain 3^5, so their residue is zero. Check exact forward prefix feasibility, and combine prefix/suffix contribution extrema at each compatible stop. This gives a safe attained extremal interval, not every integer in the interval.

The root exact check retained 302 reverse states, 56 stop states, and 30 residues, matching a separate forward calculation. A fixed bounded lattice with 130 initial candidates retains 44 by the anchored hull, 24 by mod27, 13 by mod81, 6 by mod243 and 5 by boundary-conditioned exact intervals. Example remaining candidate C=15929016175742497 has mod243 residue160 but is above both compatible stop interval maxima, 14264745944061319 and 12680248488269191. The five survivors are not claimed to be valid trajectories or globally ruled out by this check.

## Separate initial maximal-run constraint

If a positive odd start has exactly p initial odd accelerated steps, then p odd steps imply n=2^p u-1 with odd u, and the next state is 3^p u-1. Exactly g>=1 even steps followed by odd forces 3^p u ≡ 1+2^g (mod 2^(g+1)); merely observing part of a run is weaker. The least positive solution fixes the least start. For a first coefficient fall at k,q, normalized affine contribution C/3^q is bounded above by 1-(2/3)^p+(q-p)/3 because each later odd contribution is at most 1/3 under preterminal coefficient survival. Thus non-descent requires (2^k-3^q)n <= 3^q times that bound.

In the separate 81-step, 51-odd family of start703, the first eight bits are 11111101, p=6,g=1. The least compatible u is3 modulo4, so the least start is191. Exact coefficient denominator 2417851639229258349412352 and numerator 2153693963075557766310747, normalized bound 34800/2187, give a non-descent upper bound129. Thus all first-coefficient-fall words of this fixed length/count with this exact initial maximal run descend below their own start. It does not say that arbitrary first-fall words descend.

These are two different fixed families and observations. No live timing, historic priority, AI causal benefit or global Collatz solution is claimed.
