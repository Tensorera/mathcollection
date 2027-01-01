# Chapter 18 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L36-L40)

**Status:** Solved

Suppose $(f_n)$ is dense in $C(X)$ and put $U_n=\{x:|f_n(x)|>1/2\}$. For any open $G$ and $x\in G$, normality gives a continuous $h:X\to[0,1]$ with $h(x)=1$ and $h=0$ on $X\setminus G$. Choose $n$ with $\|f_n-h\|_\infty<1/3$. Then $x\in U_n\subset G$. Hence the $U_n$ constitute a countable base.

Conversely let $\mathcal U$ be a countable base. For each pair $U,V\in\mathcal U$ with $\overline U\subset V$ choose continuous $0\le h_{U,V}\le1$ equal to one on $\overline U$ and zero off $V$. Given $x\in G$ open, regularity and the base give $x\in U\subset\overline U\subset V\subset G$. Thus this countable family separates points and is nonvanishing at each point. Corollary 18.10 gives density of its finite-product span. Restricting coefficients to $\mathbb Q+i\mathbb Q$ produces a countable dense set by approximation of finitely many coefficients.

For the finite-supremum version in the hint, any compact $K\subset G$ open is covered by finitely many such $U$ with corresponding $V\subset G$. The maximum of their functions equals one on $K$ and zero off $G$. For a continuous $0\le h\le1$, use these maxima $u_j$ for $K_j=\{h\ge j/n\}$ inside $G_j=\{h>(j-1)/n\}$, taking zero for empty $K_j$. Then $n^{-1}\sum_{j=1}^nu_j$ differs from $h$ by at most $1/n$ pointwise. Scaling and decomposing into real and imaginary positive and negative parts proves the stated span density. Finally the compact Hausdorff metrization criterion identifies second countability with metrizability.
