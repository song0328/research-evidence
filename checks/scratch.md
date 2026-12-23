# Temporary storage for one-write linear maps

For a square matrix A over a field compute y = Ax in the array initially holding x. Fix the order of the destinations. Each destination may be written once, with its final value. One assignment evaluates a linear combination of the current words before writing one word. Temporary words may be changed repeatedly. The program has no other data-dependent state.

For each prefix S of the order, compute

    d(S) = rank A[:,S] − rank A[S,S].

The minimum number of temporary field elements equals the largest d(S).

## Necessity

Outside S the original inputs are still visible. Quotienting out those coordinate rows leaves the visible rows with rank rank A[S,S]. Adding all target rows raises this to rank A[:,S]. The temporary rows must bridge the difference or some target cannot be produced. Over a finite field with q elements even nonlinear temporary encodings need this many words. On each nonempty fibre with fixed visible values the output takes q^d(S) different values, and a deterministic continuation must distinguish them.

## Sufficiency with single-word writes

Let k be the maximum deficiency. Keep all output forms in the span of the visible and temporary words. At a step, work modulo the data words left unchanged by this step. Write x for the coordinate about to disappear, t for the k temporary words, and W for the image of the target row space in this quotient. The invariant gives W contained in span(x,t). The next deficiency gives dim W at most k+1, since the next output y adds at most one dimension.

If dim W is at most k, choose target forms whose images form a basis of W modulo the line spanned by x. Store them one at a time. Each chosen form must involve an as yet unassigned temporary word with nonzero coefficient, by independence modulo x and the forms already stored. Overwrite that word. This preserves the whole span because one can solve for its old value. At most one more target direction remains to span W without x. If needed there is a spare slot for it, so compute it before committing y. The new temporary words now suffice even without x.

If dim W equals k+1, x and the temporary words form a basis of W. The image of y is nonzero, or the new deficiency would exceed k. If its x coefficient is nonzero, writing y directly preserves the span. Otherwise some t_j has a nonzero coefficient. First replace t_j by t_j + x. In the new basis y has nonzero x coefficient even in characteristic two. Write y. Both operations preserve the span and change just one word apiece.

The initial data span all outputs, so induction completes the construction. For an unspecified order one can minimize this maximum over permutations. There is no complexity or real-machine performance claim.

For example, swapping two coordinates requires one temporary word. The identity requires none. The result is about exact field operations and final-only writes. It does not model floating-point roundoff, instruction costs or hardware registers.

Run [scratch.py](scratch.py) with Python 3 to compare the formula against direct reachability on every binary 3 by 3 matrix and each of the six orders.
