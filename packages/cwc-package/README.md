# Fixed-core constant-weight code package

This package makes two restricted computational optima inspectable: 646 codewords with a specified 547-word core, or 642 when a specified order-five coordinate symmetry is also required. It contains the complete problem inputs, two completion witnesses, exact graph upper-bound certificates, verification code, tests, and a full technical note.

It does not establish the unrestricted A(32,12,15), a world record, or priority. No private research notes, personal data, or actual neuron topology is needed.

## Quick check: no dependencies

Tested with Python 3.13.15; the quick checker requires Python 3.10 or later.

```
python -S verify.py
python -S tests.py
```

The first command checks file hashes, the exact inputs and symmetry, both witnesses, and exact upper certificates. It DOES NOT recompute the candidate universe. A quick pass must not be described as a fresh proof of candidate completeness.

## Full check: recompute all candidates

Use a virtual environment with Python 3.13, the version used for the recorded run. Activate it using the command appropriate for your operating system, then run:

```
python -m pip install -r requirements-full.txt
python verify.py --full --max-seconds 300
python test_enumeration.py
```

The full check examines all 565,722,720 weight-15 words, compares the complete accepted list, and then reports the fixed-core and symmetry-restricted optima. Initial JIT compilation is outside the enumeration time limit; the limit is checked between batches. Runtime depends on the machine. Interrupted, timed-out, or mismatching runs do not pass.

Successful output includes 240 candidates, extension bound 99, 46 admissible orbits, orbit bound 19, and witnesses of sizes 646 and 642. Only full mode reports `FULL SPACE RECOMPUTED AND MATCHED`.

## File guide

- `TECHNICAL_NOTE.md`: complete definitions, reductions, certificate argument, and scope.
- `definition.json`: parameters and zero-based coordinate permutation. Bit 0 is the least significant bit.
- `data/core547.hex`: the exact fixed core S.
- `data/candidates240.hex`: the ordered candidate list F; full mode recomputes it.
- `data/completion646.hex`, `data/completion642.hex`: actual lower-bound witnesses.
- `certificates/extension99.json`: 35-node case split with rational conflict-clique covers.
- `certificates/orbits19.json`: one rational conflict-clique cover for the admissible orbit graph.
- `proofcheck.py`: dependency-free semantic and exact certificate checks.
- `enumerate_candidates.py`: exhaustive, optionally accelerated enumeration.
- `verification.json`: recorded fresh checks and tested versions, without machine identifiers.
- `manifest.json`: SHA-256 values of the package files, excluding the manifest itself.

## Optional certificate regeneration

```
python -m pip install -r requirements-certificate.txt
python make_certificates.py
```

The producer has a 180-second / 20,000-node limit per graph. It writes new certificates to `generated-certificates` in the current directory, leaving the delivered certificates and manifest unchanged. The floating-point LP solver only proposes a certificate: `proofcheck.check_upper` checks its exact integer inequalities before the producer accepts it. Different solver versions can produce different valid certificates.

## What the proof trusts

The written reductions, executable checker, Python integer arithmetic, and the complete enumeration implementation. No numerical solver's optimum flag is needed to check the delivered upper bounds. This is a finite computer-assisted proof, not a proof-assistant formalization. Checksums detect changed files; they are not evidence of mathematical novelty or external review.

See the public source construction at https://aeb.win.tue.nl/codes/cwc/d12/a32.12.15.646H and Brouwer's table at https://aeb.win.tue.nl/codes/Andw.html. The public 646 construction predates this note and is not claimed as new.
