# Chapter 14 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L42)

**Status:** Solved

On each partition the triangle inequality for increments gives subadditivity of variation after taking suprema, and scalar multiplication gives absolute homogeneity. Thus bounded-variation functions form a vector space with pseudonorm $V$. Since $|\alpha(s)-\alpha(t)|\leq V(\alpha)$, the kernel consists exactly of the constants.

Represent each class by the unique function with $\alpha(a)=0$. Then $\|\alpha\|_\infty\leq V(\alpha)$. A variation-Cauchy sequence of these representatives converges uniformly to some $\alpha$ vanishing at $a$. Given $\varepsilon>0$, choose $N$ so that $V(\alpha_n-\alpha_m)<\varepsilon$ for $n,m\geq N$. For each fixed partition pass to the limit in its finite sum of absolute increments as $m\to\infty$. Taking the supremum over partitions gives $V(\alpha_n-\alpha)\leq\varepsilon$ for $n\geq N$, proving that $\alpha$ has bounded variation and that the quotient is complete.

For $a<b$ the Stieltjes integral is unchanged by adding constants to the integrator. It defines a linear map of norm at most one by $|\int f\,d\alpha|\leq\|f\|_\infty V(\alpha)$. Example D, transported by the affine homeomorphism of the intervals, gives surjectivity. Taking $\alpha(t)=(t-a)/(b-a)$ and $f=1$ gives equality in the norm bound.

The final assertion fails for the allowed degenerate interval $a=b$. The variation quotient is then zero while $C([a,a])^*$ is one-dimensional, so the integral map has norm zero and is not onto.
