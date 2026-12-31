# Chapter 18 · Universality of the Cantor set and interval

**Label:** The results of the preceding problem are frequently expressed by saying that $\mathcal{C}(X)$ is “universal” for Banach spaces

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L50)

**Status:** Solved

For a separable Banach space $E$, Problem H gives an isometric embedding into $C(X)$ with $X$ nonempty compact metrizable. Problem 4T supplies a continuous surjection from the Cantor set $C$ onto $X$. Pullback along it is an isometry by Problem G, so $E$ embeds isometrically in $C(C)$.

Given $f\in C(C)$ define $Lf=f$ on $C$ and on each complementary interval $(a,b)$ put

$$Lf(t)=\frac{b-t}{b-a}f(a)+\frac{t-a}{b-a}f(b).$$

This is the unique affine interpolation with the given endpoint values. It is linear in $f$ and the convex coefficients give $|Lf(t)|\le\|f\|_C$. Equality of norms follows by restriction to $C$.

For continuity at $x\in C$, consider a sequence $t_n\to x$. Terms in $C$ give the correct limit by continuity of $f$. Terms in a fixed complementary interval can approach $x$ only at an endpoint, where the affine formula has the required limit. For terms in distinct complementary intervals the lengths tend to zero because the intervals are disjoint in $[0,1]$. Both endpoints then approach $x$, so the convex combinations tend to $f(x)$. If convergence failed, a subsequence with errors bounded below would admit one of these three types of further subsequence, a contradiction. Continuity inside a gap is immediate. Thus $L:C(C)\to C([0,1])$ is a linear isometry. Composing the embeddings proves that $C([0,1])$ is universal for separable Banach spaces.
