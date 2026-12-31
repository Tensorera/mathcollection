# Chapter 17 · Theorem 17.4.

**Label:** Theorem 17.4.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L350-L376)

**Status:** Solved

Given a Cauchy sequence $(f_n)$ choose strictly increasing $n_k$ such that $\|f_m-f_n\|_p<2^{-k}$ whenever $m,n\ge n_k$. Lemma 17.3 applies to $f_{n_1}$ followed by the differences $f_{n_{k+1}}-f_{n_k}$. The sum is an $L_p$ function $f$ and telescoping identifies the partial sums with $f_{n_k}$. The tail estimate gives $\|f-f_{n_k}\|_p\le\sum_{j\ge k}2^{-j}$. For $n\ge n_k$, the triangle inequality bounds $\|f_n-f\|_p$ by $2^{-k}+\sum_{j\ge k}2^{-j}$, tending to zero. This proves completeness for every $1\le p\le\infty$ on the almost-everywhere quotient.
