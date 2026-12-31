# Chapter 13 · Example E.

**Label:** Example E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L484)

**Status:** Solved

For $f_n(t)=e^{int}$ one has $\|f_n\|_\infty=1$ and $\|Lf_n\|_\infty\geq n-\|p\|_\infty$, proving unboundedness on the indicated domain with the sup norm. Surjectivity follows by solving $y'-py=q$ with, for example, $y(a)=0$ as in Example B.

Suppose $f_n\to f$ and $Lf_n\to g$ uniformly. Then $f_n'=Lf_n+pf_n\to g+pf$ uniformly. Passing to the limit in $f_n(t)=f_n(a)+\int_a^t f_n'(s)\,ds$ gives $f(t)=f(a)+\int_a^t(g+pf)(s)\,ds$. The integrand is continuous, so $f\in C^1$ and $Lf=g$. Thus the graph is closed even in the product of the two ambient spaces of continuous functions.
