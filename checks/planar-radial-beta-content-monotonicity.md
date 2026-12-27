# Planar radial convex hull depth and expected beta-content

Research note, 27 December 2026. Scope: dimensions one and two of Kabluchko–Steigenberger's [Conjecture 6.15](https://arxiv.org/pdf/2503.22488#page=52), with the source's assumptions on dimension one; higher dimensions remain open in this note. The planar theorem is more general than the beta model. No claim of priority or external peer review. Earlier background: Liu's [simplicial depth](https://doi.org/10.1214/aos/1176347507) and Wendel's origin containment formula.

## The planar theorem

Let independent rotation-invariant planar vectors have arbitrary radial laws. Then the probability h(r) that their convex hull contains (r,0) is nonincreasing in r>=0. Condition on which radii vanish: if at least one is zero, convexity proves the assertion pathwise. Otherwise all fixed-line events have probability zero. For n>=2 write F_j for the continuous symmetric CDF of a projection of X_j and R_i for its radius. For independent uniform U,
$
1-h(r)=\frac12\sum_i E\left[\prod_{j\ne i}F_j(D_i)+\prod_{j\ne i}(1-F_j(D_i))\right],
\qquad D_i=\min(r,R_i)|\sin U|.
$
This is an equality of marginal expectations, not a nesting claim for realized random hulls.

Proof: displacement directions from (r,0) fail to surround the query precisely when a unique cyclic gap exceeds pi. Its successor i is the unique direction with all other displacement directions strictly on its left. Condition on X_i and use independence; reflect across the horizontal axis to average the two products shown. The argument also works for two points (containment has probability zero); one nonzero radial point has zero probability of hitting any fixed query.

The perpendicular distance from the origin to the line through the query and a uniform point on a radius-R circle has the law min(r,R)|sin U|. For a line angle theta modulo pi, solve R sin(phi-theta)=-r sin(theta). The two preimage Jacobians have absolute sum 2 max(1,r cos(theta)/sqrt(R^2-r^2 sin^2(theta))) for theta in [-pi/2,pi/2). For r<R this is constant, giving the uniform line angle; for r>R changing variable w=r sin(theta) gives density 1/(pi sqrt(R^2-w^2)), |w|<R. The case r=R follows by continuity, or the single nondegenerate preimage of derivative 2. This proves the distance identity. For d>=0 all F_j(d)>=1/2. The partial derivative of the sum of products with respect to any one F_j is the difference of the two products of the other factors, hence nonnegative. Coupling D_i by the same R_i,U proves the result.

## Beta laws

In dimension two the independent query has R^2 distributed as Beta(1,beta+1), with the boundary law at beta=-1. Its squared radius decreases stochastically in beta, by the survival function (1-u)^(beta+1). Therefore E h(R) increases. For n>=3 the beta vertex projections have strictly increasing CDF on (0,1), and each vertex radius exceeds any r<1 with positive probability. In the formula above this makes h strictly decreasing on [0,1], so the content is strictly increasing in the query parameter. For n=2 the planar content is zero.

In dimension one the source excludes beta_i=-1 for vertices. For 0<=r<1 the probability of missing the random interval is prod F_i(r)+prod (1-F_i(r)); this increases strictly for n>=2 by the same product argument. The query radius squared is Beta(1/2,beta+1) for beta>-1, stochastically decreasing by monotone likelihood ratio, and the beta=-1 query is supported at the endpoints, which no vertex reaches. Hence the source conjecture holds under its actual dimension-one assumptions. With vertex atoms at the endpoints outside those assumptions, that endpoint assertion need not hold.

## Checks and limitations

An exact control used directions (±3,±4),(±4,±3), radial arrays (1,1,1),(1,2,3),(2,1,2,3),(1,1,2,3,4), and translated queries r=0,1,3,5,8 in the same coordinate scale. For each tuple without collinear displacement pairs, count oriented left witnesses by integer determinants; compare with containment in a triangle by three signed determinants. 123,300 generic tuples agree, 55,792 inside, 66,140 excluded degeneracies. These checks supplement the analytic proof; no higher-dimensional theorem or firstness asserted.
