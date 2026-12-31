# GTM036 · 4E

- **Statement:** [ch02-ex01-problems.tex · 4E](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

Assume $X$ nonempty as necessary and increase $r$ to zero if negative. Starting anywhere iterate $x_{n+1}=f(x_n)$. Successive distances are at most $r^n d(x_0,x_1)$ by induction, so geometric tails prove Cauchyness. Completeness gives a limit fixed by continuity. Two fixed points would have distance at most $r$ times itself, hence coincide.

For local Picard existence first take a closed rectangle inside $U$ centered at $(a,b)$ with positive half-widths and vertical half-width $k$. Continuity bounds $\vert\phi\vert$ there by some finite $m$ even if unbounded on $U$. Shrink horizontal half-width $h$ until $hm<k$ and $hl<1$. Continuous functions on the horizontal interval valued in the vertical interval are complete in supremum distance by uniform convergence and closedness. Use upper integration limit $x$ (the printed $r$ is undefined). The integral operator differs from $b$ by at most $hm$ and output differences are bounded by $hl$ times input distance. Its fixed point solves the equation by the fundamental theorem of calculus. Any solution satisfies the integral equation and cannot first reach the vertical boundary by the same $hm$ bound. Restricting to shorter intervals gives local uniqueness. Global existence is not implied.
