# Chapter 14 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L187-L191)

**Status:** Solved

(i) The notation $A^c$ in the printed statement must mean the interior here. If it means complement, the assertion fails already for $A=[-1,1]$ in $\mathbb R$. Continuity of convex combinations shows that $\overline A$ is convex when $A$ is. For $x,y\in A^\circ$ choose a common zero-neighborhood $V$ with $x+V,y+V\subset A$. For $0\leq t\leq1$, combining $x+v$ and $y+v$ gives $tx+(1-t)y+V\subset A$, proving interior convexity. Balancedness passes to closures by continuity. For interiors, multiplication by a nonzero scalar of modulus at most one is open and maps $A$ into itself. If $A$ is absolutely convex with nonempty interior, the midpoint of interior points $x,-x$ shows $0\in A^\circ$, covering the zero scalar as well.

If $A$ is absolutely convex and nonempty, write $\alpha x+\beta y$ as a convex combination of phase multiples of $x,y$ and zero, with weights $|\alpha|,|\beta|,1-|\alpha|-|\beta|$. Conversely the proposed condition yields convexity by using $t,1-t$ and balancedness by using $\alpha,0$. Finite sums with coefficient absolute sum at most one contain $M$ and are stable under the same two-vector operation by the triangle inequality. Every absolutely convex superset contains those sums by convexity and balancedness, proving minimality. For $M=\varnothing$ the empty hull is obtained by taking no admissible positive-length combinations. Closure preserves the relevant properties, and every closed convex or absolutely convex superset contains the closure of the respective hull. This proves the final assertion.

(ii) The compactness claim fails for general F-spaces. Take $E=\ell_p$ with $0<p<1$ and complete metric $d(x,y)=\sum_j|x_j-y_j|^p$. Completeness follows by taking coordinate limits of a Cauchy sequence and passing to the limit in finite partial sums of the distance. Choose $0<a<(1-p)/p$ and $K=\{0\}\cup\{n^{-a}e_n:n\geq1\}$. This is compact because the displayed sequence converges to zero. Yet $z_N=N^{-1}\sum_{n=1}^N n^{-a}e_n$ lies in the convex hull and $d(z_N,0)=N^{-p}\sum_{n=1}^Nn^{-ap}\geq N^{1-p-ap}\to\infty$. Its closed convex hull cannot be compact. The hint fails because quasinorm balls need not be convex.

For a locally convex F-space the corrected result follows as suggested. Given a zero-neighborhood $U$, choose a convex zero-neighborhood $V$ with $V+V\subset U$. Compactness gives a finite set $B\subset K$ with $K\subset B+V$. Convexity yields $\operatorname{conv}K\subset\operatorname{conv}B+V$. The finite hull is compact as the continuous image of a finite-dimensional simplex, so it is covered by finitely many translates of $V$. Hence the hull of $K$ is covered by finitely many translates of $U$. Its closure is totally bounded and complete, and therefore compact.
