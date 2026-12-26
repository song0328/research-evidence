# Fixed-target random tree search: positivity and exact fairness

Fix target o on a finite tree. Players alternate guessing uniformly from the surviving component containing o. A wrong guess deletes the vertex and discards components not containing o. The first player wins with probability ≥1/2. For n≥2 equality holds iff o is a leaf or the center of an odd-degree star. For a singleton the probability is1.

## Priority representation
Assign independent continuous uniform priorities to vertices and choose the minimum priority in the surviving component. Restricting a uniform random permutation gives the same uniform guesses. A nonroot v is guessed before o iff its priority is less than every other priority on its path to o; an earlier smaller path vertex separates it or hits o, while off-path cuts do not. If N counts these path-record vertices, the signed advantage is E[(-1)^N].

Root at o. For an attached branch A with ancestral minimum-priority threshold 1−x, let F_A(x) be the expected parity sign of its records. Let P(x)=∏F_child(x), empty product1. Conditioning on branch-root priority gives F_A=𝒜(P)=xP−∫_x^1P(y)dy. The target advantage is ∫_0^1∏_branches F_A(x)dx.

## Legendre cone
Write L_k(x)=P_k(2x−1). Their nonnegative-coefficient cone is closed under multiplication by the classical identity [DLMF 34.3.19](https://dlmf.nist.gov/34.3.E19). Orthogonality gives the integral as the L_0 coefficient. Recurrence and integration yield 𝒜(L_0)=L_1 and, for k≥1,
𝒜(L_k)=(k+2)/(2(2k+1))L_(k+1)+(1/2)L_k+(k−1)/(2(2k+1))L_(k−1).
All coefficients are nonnegative; the constant coefficient vanishes. Induction puts every branch in the cone, so the target-product integral is nonnegative.

## Equality
Every branch has positive L_1 coefficient; nonsingleton branches also have positive L_2. The child product dominates a positive L_1^d term for d children; odd d has positive L_1 projection and even d≥2 positive L_0 and L_2 projections. Applying 𝒜 gives the stated strict coefficients. A target leaf has one branch of integral zero. Even target degree d≥2 gives a positive L_1^d contribution to the integral. For odd degree d≥3 all singleton branches give L_1^d and zero integral; otherwise the L_2 term from a nonsingleton branch and L_1 from all others yield integral (1/2)(3/(d+2)−1/d)>0. Other contributions are nonnegative. Thus equality is exactly as claimed. Under uniform target the even-n star uniquely attains1/2; odd stars attain1/2+1/(2n²), without claiming a general sharp odd-n bound.

## Independent checks and scope
Direct recurrence on surviving component S: f(S)=[1−Σ_{v∈S\{o}} f(component of o in S−v)]/|S|, f({o})=1. All 8,476 labeled rooted cases n2..6 matched equality; earlier exact checks cover 7,813 rooted unlabeled trees through n12 and 257,511 priority permutations through n7. [Boppana–Lewis, §6.4](https://arxiv.org/pdf/2008.11543) asks the fixed-target lower bound and already treats leaf equality. [Takumi Kubo’s 2026 symposium program](https://sites.google.com/view/rensukyo2026/program) reports a spider-root proof. The Legendre product identity is classical. The random-target upper extremum, historical priority and external peer review remain unclaimed.
