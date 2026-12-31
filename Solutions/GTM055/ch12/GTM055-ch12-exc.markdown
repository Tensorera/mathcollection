# Chapter 12 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L15-L27)

**Status:** Solved

For $1\le p\le\infty$ let $q$ be conjugate, including $q=\infty$ at $p=1$ and $q=1$ at $p=\infty$. The scalar triangle and Hölder inequalities give $|(Tx)_i|\le\sum_j|\alpha_{ij}x_j|\le\|r_i\|_q\|x\|_p$. At the endpoints the same bound follows by taking the maximum of the appropriate factor outside the sum. Taking the output $p'$-norm gives $\|T\|_{p\to p'}\le(\sum_i\|r_i\|_q^{p'})^{1/p'}$ for $1\le p'<\infty$ and $\|T\|_{p\to\infty}\le\max_i\|r_i\|_q$. These include the requested estimates with either endpoint as input or output.

In particular the exact $\infty\to\infty$ norm is $\max_i\sum_j|\alpha_{ij}|$, since for a maximizing row the unit-ball vector with entries conjugate phases of its nonzero entries makes that row sum equal to its absolute row sum. For the $1\to1$ norm, summing instead by columns gives $\|Tx\|_1\le(\max_j\sum_i|\alpha_{ij}|)\|x\|_1$, with equality at a maximizing coordinate vector. More generally the same column triangle argument gives the exact $1\to p'$ norm as the largest column $p'$-norm.
