# Chapter 10 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L137-L145)

**Status:** Solved

Write $C_c(X)$ for the book's $\mathcal C_0(X)$. For each relatively compact open $V$, choose $h_V\in C_c(X)$ with $0\le h_V\le1$ and $h_V=1$ on $\overline V$. Let $Y$ be the one-point compactification, or $X$ itself when compact. On $C(Y)$ the formula $L_V(g)=\varphi(h_Vg|_X)$ defines a positive linear functional. Theorem 10.9 gives a finite regular representing measure $\tau_V$ on $Y$. For $f\in C_c(X)$ supported in $V$, its zero extension to $Y$ is continuous and $\varphi(f)=\int f\,d\tau_V$.

For two such open sets $V,W$ the representing measures agree on $V\cap W$. Indeed, for any compact $K\subset V\cap W$, outer regularity gives open neighborhoods of $K$ within the intersection whose excess over $K$ is arbitrarily small for both measures, by intersecting the two approximants. A continuous cutoff equal to one on $K$ and supported in such a neighborhood has the same integral for both measures. Squeezing proves equality on $K$, and inner regularity gives equality on all Borel subsets of the intersection.

For a topologically bounded Borel $E$ choose such a $V$ containing $\overline E$ by A and define $\mu_0(E)=\tau_V(E)$. Agreement on overlaps gives independence, and one common $V$ for any bounded union gives local countable additivity. These local data are inner regular, so the compact-supremum extension proved in R(iv) gives a semiregular Borel measure $\mu$. Each $f\in C_c(X)$ has support inside one such $V$, giving $\varphi(f)=\int f\,d\mu$.

For uniqueness two semiregular candidates are regular on every relatively compact open piece by M. Applying the compact cutoff comparison there gives equality on every compact set. Inner regularity gives equality on all Borel sets. The local regularity supplied by the representing measures is essential in using R(iv).
