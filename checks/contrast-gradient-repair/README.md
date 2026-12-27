# Certified contrast feasibility and joint repair for opaque Oklab gradients

This is a scoped mathematical model, not a claim about rendered browsers or legal accessibility compliance. The palette is the official public Tailwind CSS v4.1.17 [theme.css](https://github.com/tailwindlabs/tailwindcss/blob/v4.1.17/packages/tailwindcss/theme.css), SHA256 5d1f0002f98471fa59bc53ec2bd2488ff3e4661d965f7fa665408218d63187cb. We do not redistribute that stylesheet here. Original color names are cyan-500, blue-500, indigo-600, pink-500, purple-500.

Fix the original hue of each stop. Let L and C vary jointly with maximum Euclidean Oklab stop displacement minimized. Require all points of each opaque Cartesian Oklab interpolation segment in SDR sRGB gamut and sufficient white-text contrast (at least 4.5, using explicit pinned conversion and luminance model). A polynomial interval proof with exact rational enclosure, cubic Bernstein tests and disk exclusion establishes a global bracket, not just a sampled or heuristic feasible result. Lower exclusion uses one necessary endpoint bound; upper proof covers the entire segment or all tracks simultaneously.

Results (each bracket width 1/500000):
- Cyan-500 → blue-500: [0.161724,0.161726], 469 proof tree nodes, certified contrast lower 4.500009653368132.
- Indigo-600 → pink-500: [0.055366,0.055368], 933 proof tree nodes, certified contrast lower 4.500009748031967.
- Three tracks with five shared variables: cyan→blue, indigo→pink, purple→pink. Joint bracket [0.161724,0.161726], 469 tree nodes.
- Independently repaired endpoints need not give a feasible whole segment: at t=.5 one negative red-channel upper (−.0015627459380512536), at t=.75 another in-gamut point contrast upper 4.475597739642349. These numerical render-free countercontrols are from the specified mathematical model.

## Reproduce

Download the exact official stylesheet above with its filename theme.css. Keep the four adjacent original mathematical verifier/certificate files. Run with Python 3 standard library:

```sh
python -B verify.py theme.css proof.json
python -B verify-multi.py theme.css multi-proof.json
```

Both commands independently execute to exit0 with expected brackets, seven malformed/tamper controls rejected. Original program data and certificate files preserved byte-for-byte; no third-party stylesheet included. SHA256: verify.py fb7345bbb91537eaddba2723efe757462df1787bc2cab77fa6c0199fd6fdb104; verify-multi.py 97d6e1a9f19ba95b4285c762d2306f6dfbe471c8f9925dd20019d8d1b0607d51; proof.json 33eed088874158bfb8fd5a4200da801794810efbf67abe008f3a9c733ba93dcf; multi-proof.json a0d3a63db2f92f8d62cf3c0026a0a5372867dd86199ac9f612c1c5b83dc8a0cb.

## Prior scope and limits

Established Oklab model [Ottosson original](https://bottosson.github.io/posts/oklab/), [W3C CSS Color 4](https://www.w3.org/TR/2026/CRD-css-color-4-20261217/), and [WCAG contrast criterion](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum) supply color and threshold context. The proof addresses an opaque explicit Cartesian interpolation model re-instantiated from public palette tokens and given tracks. It does not establish actual browser gamut mapping, glyph rendering, WCAG compliance, user perception, runtime superiority, or historical priority. Established interval/global optimization methods are credited; specific reproducible constrained whole-gradient and shared-track proof is the scoped result.
