# Chapter 18 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L16)

**Status:** Solved

Assume $a<b$. For a complex Borel measure $\xi$ on $[a,b]$ define $\beta_\xi(b)=0$ and $\beta_\xi(t)=-\xi([t,b])$ for $a\le t<b$. If $t_n\uparrow t<b$, the sets $[t_n,b]$ decrease to $[t,b]$. Continuity of the finite measure proves left continuity on $(a,b)$. The increments for any partition are the measures of the successive half-open intervals $[t_{j-1},t_j)$, with the final interval $[t_{N-1},b]$ including $b$. Thus $\operatorname{Var}(\beta_\xi)\le\|\xi\|$.

For continuous $f$, each tagged Stieltjes sum is the integral of a step approximation to $f$ over these disjoint pieces. Uniform continuity gives $\int_a^b f\,d\beta_\xi=\int_{[a,b]}f\,d\xi$. Theorem 18.3 and the Stieltjes variation estimate now give $\|\xi\|\le\operatorname{Var}(\beta_\xi)$, proving equality. Conversely every bounded-variation $\beta$ left-continuous on $(a,b)$ and normalized by $\beta(b)=0$ has this form. Indeed reflect the interval by $t\mapsto a+b-t$ and negate the function. The resulting function vanishes at $a$ and is right-continuous in the interior, so Example A supplies its cumulative measure. Reflecting that measure back gives $\beta_\xi=\beta$. Hence this normalized left-continuous subspace represents the dual isometrically.

As in Example A, endpoint continuity is not imposed at the normalization endpoint, allowing an atom there. For $a=b$ the variation quotient is zero whereas the continuous-function dual is one-dimensional, so the proposed variation-space identification requires a nondegenerate interval.
