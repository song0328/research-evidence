# Negative answer to Gateva-Ivanova–Ivanova-Rohling Open Question 2.3
Scoped negative answer and infinite family; verified by exact polynomial arithmetic. Source https://arxiv.org/html/2612.33450v1 (20 Dec 2026), Open Question2.3 lines352–355: connected Lyndon pair (N,W), some atom l and 2-chain ω same multidegree, is ambiguity necessarily unsolvable? Source verifies positive for |N|8 in two/three generators and earlier |N|6,7 in two. We give connected infinite counterexample family; no claim all dimensions or standard-pair classification. Source Definitions1.3,1.4,1.5,1.6,1.10,1.12,1.14 and C1/C2 lines 140–167, 235–301 govern exact semantics. Prior search exact arXiv, title, Question2.3, word strings aabab/ababb/aabbab, AI registries; no matching solution found. 2022 original Gateva-Ivanova https://pure.mpg.de/rest/items/item_3391167_3/component/file_3391168/content supports sufficient direction (no shared multidegree -> all ambiguities solvable), not converse. No world-first assertion.

## Infinite family and exact small instance
Alphabet a<b. For integers p,q≥3,
N_{p,q}={a,b}∪{a^i b^j : 1≤i≤p, 1≤j≤q}.
All two-run listed are Lyndon; every Lyndon proper contiguous subword of a^i b^j is either a letter or a^r b^s with r≤i,s≤j. Thus C1 and C2; source duality defines W minimal excluded Lyndon antichain, pair valid. N connected by Definition1.10: every length1..p+q occurs (positive i,j feasible for each length2..p+q). |N|=pq+2, infinite family. Small p=q=3 has N11 exactly ["a","aaab","aaabb","aaabbb","aab","aabb","aabbb","ab","abb","abbb","b"].
Set u=aabab, v=ababb, z=aabbab, ω=aababb, l=aaabbb∈N. Words u,v,z Lyndon and excluded (more than two runs). Proper Lyndon substrings exact:
u: a,aab,ab,b;
v: a,ab,abb,b;
z: a,aab,aabb,ab,abb,b.
All in N, hence u,v,z∈W (and no others needed for proof). All binary Lyndon words up to length4 are a,b,ab,aab,abb,aaab,aabb,abbb, all in N; hence every obstruction length≥5. The overlap u b = a v = a a b a b b with h=a, overlap b_segment=abab, t=b gives 2-prechain. No proper prefix length≤5 can be a 2-prechain (two W of lengths≥5 with nonempty left/right residual and overlap implies total length≥6). It is therefore a 2-chain per exactly source Definition1.12. l and ω both contain a³ b³.
## Exact Lie identity (solvability in literal Definition1.14, any char0)
Set C=[a,b], D=[a,C], E=[C,b], F=[a,E].
Right-standard factorizations (longest Lyndon suffix): aab=(a,ab), abb=(ab,b), aabb=(a,abb), u=(aab,ab), v=(ab,abb), ω=(a,ababb), z=(aabb,ab). Therefore [u]=[D,C], [v]=[C,E], [ω]=[a,[C,E]], [z]=[F,C]. Since t=b single letter, ([u]t)=[[u],b] is the regular bracketing, and h[v]=[a,[v]]=[ω]. Jacobi: [D,b]=[[a,C],b]=[a,[C,b]]+[[a,b],C]=[a,E]+[C,C]=F. Thus
([[D,C],b]−[a,[C,E]]) = ([D,[C,b]]+[[D,b],C])−([[a,C],E]+[C,[a,E]]) = [D,E]+[F,C]−[D,E]−[C,F]=2[F,C]=2[z].
Since z=aabbab is lexicographically larger than ω=aababb, same length, z≺ω in paper's degree-reverse-lex order (eq1.5), the single lower term 2[z], z∈W, is EXACT explicit allowed solvable presentation of Definition1.14. Thus Open Question2.3 answered NO. No unproven CAS claim. This relies on no prior certificate other than actual source definitions and Jacobi.
Critical mismatch: l=aaabbb is lex smaller, meaning l≻ω, not in allowed lower-term basis. Same multidegree alone neglects leading order, so it cannot force this ambiguity's obstruction. We do not claim converse of source sufficiency theorem proved or disproved globally; specifically this question asserts individual ambiguity and our counterexample answers it. We also do not claim [W] overall Gröbner basis.
## Sharp one-atom contrast
N'=N∪{z}, still C1/C2/connected since all proper Lyndon subwords z already N, u/v still excluded and minimal, ω still 2-chain, l unchanged, same composition 2[z]. But z now normal. The only three Lyndon words multidegree(3,3) are aaabbb, aababb, aabbab in ordinary lex order (enumeration exact or 20 arrangements minus periodic words, primitive rotations). Only z is lower than ω. As z has no W' subword, no lower term of Definition1.14 with W' exists, and composition 2[z] nonzero in free Lie algebra char0. Unsolvable after adding the SINGLE atom, precisely a local compatibility mismatch. This is not a claim that every atom lower than chain implies unsolvability; our counterexample l was higher.
## Independent exact controls
First code generated Lyndon words by strict minimal rotation, N downward closure and W via concatenation of pairs, computed standard bracket expansion using associative polynomial maps. Found m6, N11 among first two tested sets under predeclared family (not minimum). Second independently generated Lyndon via lex smaller than every proper suffix and enumerated all words length≤12; 747 Lyndon words, full W14 and W'18, no length<5. Their exhaustiveness for this finite N follows because any W's right standard factors are proper Lyndon subwords in N, both length≤6 so W length≤12. Also separately explicit bracket trees via BigInt dense noncommutative arrays on 2^6=64 words, coefficient-by-coefficient identity confirmed 12 nonzero coefficients [["aabbab","2"],["aabbba","-2"],["abaabb","-2"],["ababba","4"],["abbaba","-4"],["abbbaa","2"],["baaabb","2"],["baabab","-4"],["babaab","4"],["babbaa","-2"],["bbaaab","-2"],["bbaaba","2"]]. Exact counts and subwords in replay. Strong direct free associative expansion same-facts ties; hand identity is much smaller cert, no performance advantage. The key is the distinction between shared degree and a permitted lower leading word.  


## Independent mathematical audit
Direct primary read confirms literal Question2.3, definitions of Lyndon pair C1/C2, connectedness, 2-chain, and lower-term solvability via reverse lex. Verified the Jacobi identity by hand: [D,b]=F and both [D,E] cancel, leaving [F,C]−[C,F]=2[z], valid char0; char2 the composition is zero and hence still solvable, but the sharp one-atom contrast assumes char0. All p,q≥3 connected and proper substrings of u,v,z at most exponents3; minimal excluded proof valid independent p,q. Independent direct suffix test, enumerate entire binary words up to length12 (747 Lyndon), exact word membership, chain minimal prefix, right standard bracket expansion, no coefficient deviations; one-atom contrast lower word z normal and unique lower multidegree. 
```json
{
  "N": [
    "a",
    "aaab",
    "aaabb",
    "aaabbb",
    "aab",
    "aabb",
    "aabbb",
    "ab",
    "abb",
    "abbb",
    "b"
  ],
  "W": [
    "aaaab",
    "aabab",
    "ababb",
    "abbbb",
    "aabbab",
    "aaabaab",
    "aabaabb",
    "aabbbab",
    "abbabbb",
    "aaabbaab",
    "aaabaaabb",
    "aaabbbaab",
    "aabbaabbb",
    "aaabbaaabbb"
  ],
  "Lcount": 747,
  "closure": true,
  "chain": true,
  "u": true,
  "v": true,
  "w": true,
  "deviations": [],
  "nonzero": 12,
  "multidegree": [
    "aaabbb",
    "aababb",
    "aabbab"
  ],
  "controlAtom": true,
  "controlW2len": 18,
  "controlNormal": true
}
```
This supplies a negative answer to the literal open question, not a whole Gröbner basis or refined order-aware conjecture. Source scoped, no historical firstness.