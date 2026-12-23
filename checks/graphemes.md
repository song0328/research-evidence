# Counting graphemes across chunk boundaries

Run [`python -I graphemes.py`](graphemes.py) with internet access. For offline use, pass a folder containing the four original input files listed in the code, flattened to their base names. Optionally add a text argument after that folder.

This implementation follows the default extended grapheme boundaries of [Unicode 17, UAX #29 revision 47](https://www.unicode.org/reports/tr29/tr29-47.html). It applies the familiar idea of composing state machines to text chunks, as motivated by [Xi's discussion of text metrics](https://xi-editor.io/docs/rope_science_02.html). It counts clusters, without computing cursor positions or glyphs.

1. Group Unicode scalar values by the three properties used in the rules. There are 18 combinations. Track the preceding break class, emoji and Indic suffixes, and regional indicator parity. Start like a preceding control, so the first scalar adds one.
2. Enumerate reachable contexts. Repeatedly group states that agree on each immediate boundary decision and the group reached under each symbol. The stable partition gives 12 states. Induction on the remaining text justifies using one representative per class.
3. For a string w store its standalone count c and, for each input state, the outgoing state and count minus c. The vector of these pairs is the signature. Begin at the empty identity. Closing under right multiplication by every letter enumerates all reachable signatures by induction on length.
4. To concatenate A and B, follow the two state transitions and add their count offsets. The offset from the start state is the correction to c(A)+c(B). Subtract that correction from each composed offset to normalize. This represents exactly the concatenation, so the merge is associative.

There are 167 signatures, enough for a one-byte index **in addition to** the count. All 27,889 products stay in the set, with corrections −2, −1 or 0. The script checks all 766 official test lines and 2,756 splits including empty pieces. It constructs the table for verification and makes no editor performance claim.
