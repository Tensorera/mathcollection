# §3. Integral (1) on a general planar domain

**Label:** §3. Integral (1) on a general planar domain

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch01-s03-some-examples-of-problems-which-motivated-the-development-of-homology-theory-in.tex#L44)

The exact answer is the image of the period homomorphism $H_1(U;\mathbf Z)\to\mathbf R$, $[c]\mapsto\int_c\omega$. Indeed $d\omega=0$, so Stokes gives zero on boundaries, using the smooth singular homology theorem for open manifolds. Every integral 1-cycle is a finite sum of loops up to homology by joining the endpoints of its oriented edges, reversing edges with negative coefficients. Connecting each loop to a common basepoint by a path followed later by its reverse realizes the sum as one period.

For finitely many complementary components in the sphere, Alexander duality identifies $H_1(U;\mathbf Z)$ with locally constant integer functions on the complement modulo constants, via winding numbers normalized to vanish at infinity. Thus loops isolating the bounded components once give the coordinate basis and the stated finite integer combinations follow.

**Source defect.** Line 44 needs a qualification for arbitrary open sets. In $U=\mathbf R^2\setminus(\{0\}\cup\{(1/n,0):n\ge1\})$, no loop isolates zero, since its winding number is locally constant near zero. The angular form about zero has zero residue at every isolatable deleted point but has integral $2\pi$ on the radius-two circle. Individual isolatable holes therefore need not account for all periods.
