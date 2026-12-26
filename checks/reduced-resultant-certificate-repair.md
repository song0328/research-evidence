# Exact integer certificate repair: two documented polynomial examples

The [Sage integer polynomial documentation](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/polynomial_integer_dense_ntl.html) illustrates an extended-gcd certificate for (x−3)^3 and (x−15)^2 with positive constant 2,985,984. Translating x by 3 gives A=x^3 and B=(x−12)^2. Direct multiplication verifies
`(16−x)A+(x²+8x+48)B=6912`.
If integer polynomials yield constant m, reduce modulo x³ and write the relevant multiplier v=v0+v1*x+v2*x². The coefficients satisfy 144v0=m, 144v1=24v0, 144v2=24v1−v0, hence v1=v0/6, v2=v0/48. Thus 6912 divides m. The displayed witness attains the minimum positive constant. The documentation does not claim its displayed certificate is minimal.

A second example is from [Liu et al., arXiv:2506.10838v1, Example 3.4](https://arxiv.org/html/2506.10838v1#S3): f=6x²+5, g=6x²−4x+1, known reduced resultant 11. The rational pair ((5−3x)/2,(3x−3)/2) gives 11, whereas the integer pair
`U=3x³+x²−3x+3, V=−3x³−3x²−x−4`
also gives 11 by direct multiplication. Evaluation at x=−1 forces 11 to divide any integer constant certificate. Here rational syzygy repair uses S=x+1 (mod 2); the nonzero x term is needed for integral coefficients. This shows why clearing denominators of a degree-bounded rational certificate need not attain the minimum integral target without allowing higher-degree corrections.

The underlying reduced-resultant and syzygy methods are established mathematics. These are independently checked scoped applications, not a Sage bug, a novel general resultant theorem, a speed advantage or an external verification claim.
