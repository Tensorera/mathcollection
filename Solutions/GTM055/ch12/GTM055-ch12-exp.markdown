# Chapter 12 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L201-L227)

**Status:** Solved

By Problem N, $\sigma(x^n)=\{z^n:z\in\sigma(x)\}$. Taking suprema of moduli gives $r(x^n)=r(x)^n$. Problem M applied to $x^n$ gives $r(x)^n\leq\|x^n\|$. Taking roots and then the lower limit proves $r(x)\leq\liminf_n\|x^n\|^{1/n}$.

One can also see the asserted existence of the limit directly. If a power vanishes the result is immediate. Otherwise fix $k\geq1$ and write $n=qk+j$, $0\leq j<k$. For $q\geq1$ we have $\|x^n\|\leq\|x^k\|^q C_k$ with $C_k=\max(1,\|x\|,\ldots,\|x^{k-1}\|)$, taking $C_1=1$. Thus the upper limit is at most $\|x^k\|^{1/k}$ for every $k$, hence at most the infimum of all the roots, which is bounded above by the lower limit.
