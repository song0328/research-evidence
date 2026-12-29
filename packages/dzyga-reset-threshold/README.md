# Exact reset threshold and the two shortest words for the Dżyga–Szykuła automata

**Scoped theorem.** For the completed binary automaton family $A_p$ in Wang–Dong (arXiv:2610.07044v2, §2), every integer $p\ge3$ has reset threshold $3p^2+4p-1$. There are exactly two shortest words, and both map every state to $q_2$. With $c=ba$, $u=ab$, they are

$$c^p u^{p-1}D c^{p-2}(a c^{2p-2})(a c^{2p-3})\cdots(a c^p)u^p,\qquad D\in\{aaaa,abba\}.$$

Wang–Dong, [An exact compress-with-another threshold in a binary automaton family, v2](https://arxiv.org/pdf/2610.07044v2), Proposition 3 gives the upper word with $D=aaaa$; §5 reports exact thresholds for $p=3$ through $10$, and §6 asks whether the upper construction is optimal for every parameter. Their result for the first prescribed-state merger, $4p$, is separate and is not claimed here. See also [Szykuła, Synchronizing Automata: Open Problems](https://arxiv.org/pdf/2608.24245v2). This is not a proof of the general Černý conjecture. Historical priority and external peer review are not asserted.

## Reproducible proof certificate

The finite-state proof works by reversing words. For each target singleton use time zero. Each proposed reverse-image upper superset with timestamp $d$ has, for each letter, a *single* destination superset containing its entire preimage, with time at most $d+1$. No chart contains the entire state set before the claimed threshold. Taking preimages is monotone, so induction covers every word. Returning to singleton time zero cannot lie on a shortest successful path. At a shortest successful endpoint the time increases must all be exactly one; mark allowable chart states and verify tight transitions into marked states require marked predecessors and a specified letter. The single exceptional two-letter branch produces precisely the two claimed words. Existence follows from Proposition 3 and the transformation identity $a^4=abba$ on every state: after the first $a$, $M_{2p-1}$ is absent; $a^2,b^2$ then agree except the outer entry, whose two images have the same final $a$ image. This is an exact infinite certificate, not interpolation from a sample.

- `tracks.py` proposes 23 chart families, encoded using affine integer parameter constraints and the exact relative block-time increment.
- `verify.py` checks the two initial double fibers, all proper-subset and timestamp obligations, and 46 letter-transition obligations for every integer $p\ge8$. In a proposed transition, the destination chart type and local timestamp are fixed before testing all source states. Missing any source state rejects that candidate. It also verifies the marked endpoint/allowed letter language.
- `presburger.py` is a small standard-library binding to libisl, the integer set engine used in the proof check. The checker uses exact Presburger set operations, not floating-point optimization or random testing.
- `controls.py` deliberately removes a needed initial branch and forbids the second optimal word, respectively; correct behavior is rejection at the recorded counterexamples.
- `finite.py` enumerates exact shortest paths by subset BFS for $p=3$ through $10$, counting distinct words even when transitions have the same image; $p=3$ through $7$ closes the finite interval before the symbolic certificate. Both words replay to state 2.
- [Supplemental human proof in Korean](PROOF.md) gives the common walk, reverse phase expansion and forced-participation argument.

## Verification

Execute with Python 3 and libisl 0.27 GMP installed:

```sh
python3 -B finite.py
python3 -B verify.py
python3 -B controls.py
```

Independent review replayed the symbolic checker and both mutation controls from the exact original source files; all checks passed. A separately written bit-mask BFS based on the primary paper's raw matchings obtained lengths 38,63,94,131,174,223,278,339 and exactly two words reaching state 2 for $p=3$ through $10$. For the negative controls the first omitted coordinates were (8,0,14) and (8,7,13). Scope: arithmetic proof checker trusted libisl, independently executed; no proof-assistant kernel certification or independent peer review.
