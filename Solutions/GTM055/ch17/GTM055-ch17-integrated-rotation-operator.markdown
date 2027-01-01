# Chapter 17 · Integrated rotation operator

**Label:** If $\gamma \to R_{\gamma}$ denotes the representation of $Z$ on $\mathcal{L}_p(Z)$

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L894-L900)

**Status:** Solved

For each $f\in L_p(Z)$ with $1\le p<\infty$, the continuous orbit has integral $Tf=(\int_Zf\,d\theta)\mathbf1$ by Example K. This is linear, and $\|Tf\|_p\le(2\pi)^{1/p}(2\pi)^{1-1/p}\|f\|_p=2\pi\|f\|_p$, with equality for $f=\mathbf1$. The range is precisely the constant functions, so the rank is one. Also $T^2=2\pi T$, making $T/(2\pi)$ the projection onto constants.

For distinct $\gamma,\eta$, choose an arc sufficiently short that its inverse rotations by these two elements are disjoint. Applying $R_\gamma-R_\eta$ to its normalized indicator gives operator norm at least $2^{1/p}$. Thus the operator space contains an uncountable separated family, and even the rotation map has no essentially separable range because conull subsets of the circle are uncountable. Consequently the orbitwise construction does not give a Bochner integral of the operator-valued map in operator norm. It does give the asserted bounded operator by integration after evaluation on each vector.
