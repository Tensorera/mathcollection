# Chapter 4 · O.

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L203-L215)

**Status:** Solved

**(i)** Line 205 uses $\sigma$ for the distance between target points, although the target metric at line 203 is $\rho$. Use $\rho$ there. Fix $x_0$ and $\varepsilon>0$. Choose a single $f_\lambda$ uniformly within $\varepsilon/3$ of $f$. Continuity of this $f_\lambda$ gives a neighborhood of $x_0$ on which $\rho(f_\lambda(x),f_\lambda(x_0))<\varepsilon/3$. The triangle inequality through these two approximating values gives $\rho(f(x),f(x_0))<\varepsilon$, proving continuity.

**(ii)** The supremum distance is finite because both ranges are bounded and the triangle inequality bounds all pairwise distances using fixed points of the ranges. Symmetry and nonnegativity are immediate, vanishing means equality at every point, and the pointwise triangle inequality passes to the supremum. Metric convergence implies the uniform estimates directly. Conversely uniform estimates with $\varepsilon/2$ give supremum distance at most $\varepsilon/2<\varepsilon$. A uniform limit of bounded maps is bounded since it is uniformly within one of a fixed bounded map.

If $Y$ is complete and $f_n$ is Cauchy in supremum distance, each $f_n(x)$ converges to some $f(x)$. Choose a Cauchy threshold for $\varepsilon/2$ and let the second sequence index tend to infinity. The result is $\rho(f_n(x),f(x))\le\varepsilon/2$ for all $x$ beyond that common threshold. This proves uniform convergence and boundedness of $f$. Conversely a Cauchy sequence in $Y$ gives a Cauchy sequence of constant maps. If the mapping space is complete, evaluate their limit at any fixed point of the nonempty set $X$ to obtain a limit in $Y$.

**(iii)** Part (i) makes $\mathcal C_b(X,Y)$ closed under uniform limits, so it is a closed subspace of the complete bounded mapping space when $Y$ is complete. The converse again uses constant maps, which are continuous. When $X$ is compact each continuous image is compact in $Y$ and hence bounded by a finite subcover of unit balls, proving the parenthetical assertion.
