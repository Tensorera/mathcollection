# Chapter 12 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L307-L319)

**Status:** Solved

Read the absolute values of vector outputs as the norm of $F$. Put $C=\sup_{\|u\|,\|v\|\leq1}\|\varphi(u,v)\|$. Every admissible bound dominates $C$. For nonzero $x,y$, normalize both arguments to obtain $\|\varphi(x,y)\|\leq C\|x\|\|y\|$, with the zero cases following by bilinearity. Thus $C$ is the least nonnegative bound. The same normalization and the inclusion of the unit spheres in the balls identify it with the supremum of the ratios when both spaces are nonzero. If the map is zero, there is no least strictly positive bound, so the minimum convention must allow zero.

The increment at $(x,y)$ has norm at most $C(\|h\|\|y\|+\|x\|\|k\|+\|h\|\|k\|)$ for increments $(h,k)$, proving continuity. Conversely continuity at the origin gives $\delta>0$ such that both argument norms below $\delta$ imply output norm below one. Apply this to $(\delta u/2,\delta v/2)$ on the two unit balls to get $C\leq4/\delta^2$.
