# Chapter 4 · R. (Ascoli's Theorem)

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L244-L250)

**Status:** Solved

**(i)** Let $x\in\overline F$ and $\varepsilon>0$. Equicontinuity provides a neighborhood $V$ of $x$ on which $\rho(f_\lambda(z),f_\lambda(x))<\varepsilon/3$ for every $\lambda$. Choose $z\in F\cap V$. Beyond a common threshold the values $f_\lambda(z),f_\mu(z)$ are within $\varepsilon/3$. The triangle inequality through these two values gives $\rho(f_\lambda(x),f_\mu(x))<\varepsilon$. Thus $x\in F$.

**(ii)** Equicontinuity makes each map continuous, hence bounded on compact $X$. For every $x$ choose an open neighborhood $V_x$ on which every map varies from its value at $x$ by less than $\varepsilon/4$. Select a finite subcover $V_{x_1},\ldots,V_{x_k}$. Take a common upper bound of the pointwise Cauchy thresholds for $\varepsilon/4$ at the finitely many centers. Beyond that bound, comparison through the center of a covering neighborhood gives $\rho(f_\lambda(z),f_\mu(z))<3\varepsilon/4$ for every $z$. Thus the supremum distance is below $\varepsilon$. If a pointwise limit $f$ exists, let $\mu$ tend to its limit in this bound, obtaining uniform convergence. The limit is bounded and continuous by [Problem O](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L203-L215).

**(iii)** Suppose $\mathcal F$ is totally bounded. Evaluation at $x$ is $1$-Lipschitz in supremum distance, so it carries a finite $\varepsilon$-net to such a net in $\mathcal F(x)$. For equicontinuity at $x$ choose a finite uniform $\varepsilon/3$-net of functions from $\mathcal F$. Intersect their finitely many neighborhoods on which each varies from its value at $x$ by less than $\varepsilon/3$. Comparing any $f$ through a chosen approximating function at both points gives variation below $\varepsilon$ on this common neighborhood.

Conversely suppose (a) and (b) hold. Enumerate a countable dense subset as $x_1,x_2,\ldots$, permitting repetitions. From any sequence in $\mathcal F$ select a subsequence Cauchy at $x_1$ by total boundedness of the value set and [Problem P](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L220). Repeat successively at all $x_j$, always retaining a subsequence of the preceding one. The diagonal subsequence is eventually a subsequence of each chosen sequence and is Cauchy at every $x_j$. By (i) it is pointwise Cauchy on all $X$, and by (ii) it is uniformly Cauchy. Problem P gives total boundedness of $\mathcal F$. The empty family satisfies both conditions directly.

When $Y$ is complete, the ambient function space is complete by Problem O. Thus a closed family is complete and is compact exactly when totally bounded by [Problem Q](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L225-L235). Compact metric $X$ is separable by finite nets. For $Y=\mathbb C$, boundedness of each value set is equivalent to total boundedness because bounded planar sets admit finite square-grid covers of arbitrarily small diameter. This yields the final compactness criterion.
