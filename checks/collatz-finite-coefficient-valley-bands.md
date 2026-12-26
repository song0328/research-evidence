# Finite coefficient-band bounds for consecutive Collatz valley starts

**Scope.** An exact restricted calculation for the accelerated Collatz map, even x→x/2 and odd x→(3x+1)/2. This does not establish unrestricted descent or convergence and is not a firstness claim. Garcia and Tal, *A note on the generalized 3n+1 problem*, Acta Arithmetica 90 (1999), 245–250 ([DOI](https://doi.org/10.4064/AA-90-3-245-250), [original article](https://matwbn.icm.edu.pl/ksiazki/aa/aa90/aa9033.pdf)), establish that every orbit has Banach density zero (Corollary 1). The infinite fixed-band exclusion is a consequence of that earlier result, not claimed here. The finite constants below only concern the following explicit setting.

Write an actual valley state x_j=ρ_j(n+S_j), where a valley starts a maximal odd run, ρ_j=3^q/2^k is the multiplicative coefficient relative to initial positive odd n, and S_0 is initially in [0,1). Assume consecutive h such valleys in a first coefficient-supercritical prefix, each 1≤ρ_j<B. For an odd run of length r, normalized additive increment is (1−(2/3)^r)/ρ_j, and the intervening even run contributes zero. Hence cj≤S_j<j+1, c=1/(3B), and n≤x_j<B(n+j+1).

For length L parity prefixes at valley starts, bound the number N_L of abstract binary words beginning odd and admitting a common starting coefficient phase in [1,B) with completed valleys remaining within [1,B), including possible completion of a truncated final even run. For each completed run and gap at cumulative k steps and q odd steps, intersect the phase interval with [2^k/3^q, B·2^k/3^q). A final odd run can be extended; the final zero run is checked up to r+log₂ B. Exact integer cross-multiplication gives N_10=221, N_15=3660, N_18=18046 for B=4; N_20=137763, N_21=245584 for B=8. This is an upper language count, not an empirical orbit count. The language is prefix closed, N_(L+1)≤2N_L.

Let H=h−1, J=N_L+L, R=J+1, D=2^L. If H≥J then the first N_L+1 possible starts contain two agreeing L-bit prefixes; identical parity words force equal residue mod D by the usual affine induction. Distinct states have difference at least D, hence n>(D−BR)/(B−1). Equal states give a true repeated state with valley period p≤J; a copy at index ℓ≥H−p combined with the normalized correction bounds yields n>(cH−BR)/(B−1). Thus n is larger than the minimum of these two expressions. For positive η<c/(B−1), H in [BR/(c−(B−1)η),(D−BR)/((B−1)η)] suffices for n>ηH. If the first interval's upper endpoint is at least twice its lower endpoint, subsequent intervals overlap by N_(L+1)≤2N_L and D doubling, extending the bound to all larger H.

Explicit exact rational checks give:
- B=4, L=10, R=232, η=1/800, H≥11661: n>H/800.
- B=4, L=15, R=3676, η=1/108, H≥264672.
- B=4, L=18, R=18065, η=1/72, H≥1734240.
- B=8, L=21, R=245606, H≥48744000: n>H/5158.

The negative control word 100100 has locally acceptable individual odd/even blocks but no shared phase for B=4 (coefficient ratio 64/9 exceeds 4). B=8 similarly rejects 100100100 at ratio 512/27. Exact root mathematical and binary prefix enumeration supplied these counts, no runtime advantage or global Collatz proof. Classical affine/parity and orbit-density methods credited; comparison to every earlier finite bound is not established.
