# When two layers cannot be replaced by one

Run [python -I rgba.py](rgba.py). The program decides whether a given stack at a pixel has an equivalent single straight-alpha RGBA8 pixel on **every opaque background**. Contrast this discrete model with the [W3C account of group invariance](https://www.w3.org/TR/compositing-1/#groupinvariance).

Use integer channels from 0 to 255. A foreground channel f with alpha a over opaque background b returns the nearest integer to (af + (255−a)b)/255. Quantize after every layer. The denominator is odd so half-integer ties cannot occur.

For one layer the outputs at b=255 and b=0 differ by exactly 255−a, since rounding commutes with integer shifts. The endpoints of the stack therefore force the only possible alpha. Check that it agrees across channels, then try all foreground bytes per channel on all 256 backgrounds. Channels are independent once alpha is fixed, so this decides existence without enumerating every RGB background.

Take two black layers each with alpha 128. Black produces 0 and white produces 63. Hence a single equivalent layer would require alpha 192. The output at black also forces its foreground byte to be 0 in every channel. Yet a background byte of 3 turns into 1 then 0 under the stack and into 1 under that single layer. This proves impossibility. It concerns exactly the specified rounding and opaque destination, with no assumptions about a particular browser, library or color management pipeline.
