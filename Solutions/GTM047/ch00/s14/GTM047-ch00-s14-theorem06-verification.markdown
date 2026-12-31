# Theorem 14.6 — verification

**Label:** Theorem 14.6 — verification

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Theorem 14.6](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L115)

**Status:** Solved

False as printed. Line 115 assumes merely $P_0\in U\subset\mathbb R^3$. Take $U$ to be a round unit circle in a coordinate plane and $p$ a once-around loop. A PL path in the ambient Cartesian coordinates has a finite subdivision of its compact interval domain into affine pieces. Since the circle contains no nondegenerate straight segment, each piece is constant and continuity makes the whole path constant. The once-around loop has winding number one and cannot be based-homotopic to a constant loop in $U$.

For the intended open-set hypothesis the result holds. Compactness of $p([0,1])$ and openness of $U$ give $\delta>0$ such that every open $\delta$-ball centered on the path lies in $U$. Uniform continuity gives a partition on whose successive subintervals the oscillation of $p$ is less than $\delta/2$. Join successive endpoint values by straight segments with affine parametrization, obtaining a PL loop $p'$ with the same base point. For $t$ in such a subinterval, both endpoint values are within $\delta/2$ of $p(t)$, so their convex combination $p'(t)$ is also. Consequently $(1-s)p(t)+sp'(t)$ stays in $U$ and fixes the endpoints. It supplies the required based homotopy.
