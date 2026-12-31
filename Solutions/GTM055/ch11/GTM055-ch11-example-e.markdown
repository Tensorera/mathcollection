# Chapter 11 · Example E.

**Label:** Example E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L198-L216)

**Status:** Solved

Let $x_n=(x_{n,j})_{j\ge0}$ be Cauchy in $\ell_\infty$. For every fixed $j$, $|x_{n,j}-x_{m,j}|\le\|x_n-x_m\|_\infty$, so the scalar sequence converges to some $x_j$. Given $\varepsilon>0$ choose $N$ such that $\|x_n-x_m\|_\infty<\varepsilon/2$ for $m,n\ge N$. Holding $n$ and $j$ fixed and letting $m\to\infty$ gives $|x_{n,j}-x_j|\le\varepsilon/2$ for all $j$ with the same $N$. Taking $n=N$ shows $\sup_j|x_j|\le\|x_N\|_\infty+\varepsilon/2<\infty$. Taking the supremum for each $n\ge N$ gives $\|x_n-x\|_\infty\le\varepsilon/2$, proving completeness.

For finite $p\ge1$ the same coordinate limits satisfy $\sum_{j=0}^k|x_{n,j}-x_j|^p\le(\varepsilon/2)^p$ for each $k$, by passage to the limit in finite sums. Let $k\to\infty$ to obtain membership of $x-x_N$ in $\ell_p$ and convergence in norm. In finite dimension the max-norm argument and the equivalence bounds of Example B establish completeness for all the given norms as well.
