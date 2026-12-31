# Chapter 10 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L189)

**Status:** Solved

Put $\mathcal A=\mathbf S(\mathcal K_0)$. Every compact set lies in a compact $G_\delta$ by taking the level set $\{h\ge1\}$ of a compactly supported continuous cutoff equal to one there. Thus the support of each $f\in C_c(X)$ lies in some such $L$ with $\lambda(L)<\infty$. The restriction of $f$ to $L$ is measurable for the trace of $\mathcal A$, since inverse images in $L$ of closed subsets of $\mathbb C$ are compact $G_\delta$ sets in $X$. Define $\varphi(f)=\int_L f\,d\lambda$. This is independent of the choice by taking the union of two containing compact $G_\delta$ sets, again a compact $G_\delta$. A common such set for two supports gives linearity, and positivity is immediate.

Problem S gives a unique semiregular Borel measure $\mu$ representing this functional. For $K\in\mathcal K_0$, write $K=\bigcap_nU_n$ with decreasing open $U_n$. Choose continuous $0\le h_n\le1$ equal to one on $K$, with compact support in $U_n$ and all supports inside a fixed relatively compact neighborhood of $K$, by intersecting the $U_n$ with that neighborhood. Then $h_n\to\chi_K$ pointwise. All supports lie in a single compact $G_\delta$ of finite $\lambda$ and $\mu$ measure. Dominated convergence in the two integrals gives $\mu(K)=\lambda(K)$. The generators are intersection-closed and have finite measure, so 8A gives equality throughout $\mathcal A$.

Conversely a semiregular extension must integrate every compactly supported continuous $f$ as above on a containing $L$. It therefore represents the same functional, so uniqueness in S gives uniqueness of the extension.
