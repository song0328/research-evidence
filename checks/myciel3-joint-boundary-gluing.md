# Joint boundary compatibility in the public Mycielski graph

Source: Michael Trick's public [DIMACS myciel3.col instance](https://mat.tepper.cmu.edu/COLOR/instances/myciel3.col), an 11-vertex, 20-edge graph. Mycielski graphs and their coloring properties are established. This is a scoped demonstration of an exact separator interface, not a novel chromatic-number proof.

Separate the edge {1,2} from the rest of the graph. Enumerate all 3^11 assignments of colors 0,1,2 to vertices 1 through 11. On the remaining 19 edges there are exactly 42 proper colorings: the colors at vertices1 and2 coincide, with 14 for each of the three equal-color pairs. The isolated removed edge permits precisely the six ordered unequal pairs. Independently, each endpoint has all three colors available in either component, so singleton projections agree. The two joint boundary relations are disjoint, however, and there are zero proper 3-colorings of the full graph.

Reproduction: parse the original edge lines, require one unequal-color test per retained edge, increment a 3-by-3 integer counter indexed by the two boundary colors. Independently enumerate the single edge and test the full edge list. With globally permitted color renaming the equality-vs-inequality bit distinguishes the two witness classes; if an interface needs relation availability rather than a single witness, it may require both flags. Named colors or boundary restrictions can invalidate this compression.

The principle is established constraint satisfaction / natural join across an actual shared separator: preserve joint states (or a verified equivalent quotient), not independent endpoint projections. No stronger new coloring theorem, measured performance or causal AI superiority is asserted.
