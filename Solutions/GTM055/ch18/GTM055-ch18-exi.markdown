# Chapter 18 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L55)

**Status:** Solved

A continuous function vanishing at infinity is bounded because it is bounded by one outside some compact set and bounded on that compact set by continuity. The defining condition is preserved by linear combinations, using the union of the two exceptional compact sets. If $f_n\to f$ uniformly and each $f_n$ vanishes at infinity, choose $n$ with $\|f-f_n\|_\infty<\varepsilon/2$ and a compact set outside which $|f_n|<\varepsilon/2$. Then $|f|<\varepsilon$ there. Thus $C_0(X)$ is closed in $C_b(X)$.

Suppose first that $X$ is noncompact, and write $X^+=X\cup\{\infty\}$ for its one-point compactification. A continuous function on $X$ extends continuously to $X^+$ with value $L$ at infinity exactly when it has limit $L$ in the stated sense. This value is unique because a finite union of compact sets cannot exhaust $X$. The extension preserves the supremum norm since $X$ is dense in $X^+$. Consequently $C_l(X)$ is isometrically $C(X^+)$ and is Banach, while $C_0(X)$ corresponds to the kernel of evaluation at infinity.

By Theorem 18.3, $C_l(X)^*=\mathcal M_0(X^+)$, the finite regular complex Borel measures on the compactification. Each splits uniquely as $\mu+c\delta_\infty$, where $\mu$ is a finite regular complex Borel measure on $X$, extended by zero at infinity. Regularity of this extension follows from regularity on $X$ and approximation of its total mass by compact subsets of $X$. The two parts have disjoint supports in the measure-theoretic sense, so the norm is $\|\mu\|+|c|$. The corresponding functional is $f\mapsto\int_X f\,d\mu+c\lim_{x\to\infty}f(x)$. Restriction to $C_0(X)$ removes the atomic term. Hahn–Banach gives every functional there by restriction, and the annihilator of the kernel of evaluation is exactly $\mathbb C\delta_\infty$. Taking the quotient therefore identifies $C_0(X)^*$ isometrically with the finite regular complex Borel measures on $X$.

If $X$ is compact, the defining conditions are vacuous outside the compact set $X$ itself. Both spaces equal $C(X)$ and both duals equal $\mathcal M_0(X)$. In this case a limit at infinity is not uniquely determined by the stated definition.
