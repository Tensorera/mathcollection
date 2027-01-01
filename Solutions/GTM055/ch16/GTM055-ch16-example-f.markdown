# Chapter 16 · Example F.

**Label:** Example F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L481-L493)

**Status:** Solved

Use the coefficient pairing $f_a(x)=\sum_na_nx_n$ between $\ell_p$ and $\ell_q$, where $1/p+1/q=1$ and $q=\infty$ when $p=1$. For the unilateral shift $(Vx)_0=0$ and $(Vx)_{n+1}=x_n$. Hence

$$(V^*f_a)(x)=\sum_{n\geq1}a_nx_{n-1}=\sum_{j\geq0}a_{j+1}x_j.$$

The representing coefficient sequence is $(a_1,a_2,\ldots)$, which is the backward unilateral shift.

For the bilateral shift $(Ux)_n=x_{n-1}$ on sequences indexed by $\mathbb Z$, the calculation gives $(U^*f_a)(x)=\sum_{n\in\mathbb Z}a_nx_{n-1}=\sum_{j\in\mathbb Z}a_{j+1}x_j$. Thus the new coefficient at index zero is $a_1$, and the full coefficient family is the backward bilateral shift. All sums are absolutely convergent by Hölder, including the endpoint estimate $\sum|a_nx_n|\leq\|a\|_\infty\|x\|_1$. The dual identifications on the bilateral index set follow by reindexing the countable coordinates, proving both endpoint assertions as well.
