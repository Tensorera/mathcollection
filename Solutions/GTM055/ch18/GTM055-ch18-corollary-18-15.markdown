# Chapter 18 · Corollary 18.15.

**Label:** Corollary 18.15.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L814-L824)

**Status:** Solved

If $f$ admits analytic continuation to an open neighborhood $U$ of $K$, apply Proposition 18.14 with $P=\widehat{\mathbb C}\setminus K$. All resulting rational functions have poles off $K$, so their uniform limit on $K$ belongs to $R(K)$.

For the direct argument suggested in the text choose an oriented envelope $\gamma$ of $K$ in $U$. On its trace the mapping $w\mapsto[f(w)/(w-z)]_{z\in K}$ is continuous into $C(K)$, because the positive distance between the trace and $K$ bounds the denominators away from zero. Its vector-valued line integral exists by Proposition 17.20. Applying evaluation at each $z\in K$ and Cauchy's formula identifies the normalized integral with $f|_K$. Tagged sums converge in the $C(K)$ norm. Each normalized sum is a finite combination of functions $z\mapsto1/(w_j-z)$ with $w_j$ on the trace, and thus is rational with poles off $K$. This proves uniform approximation directly. For empty $K$ the conclusion is automatic.
