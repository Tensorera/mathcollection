# Chapter 17 · Example C.

**Label:** Example C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L284-L322)

**Status:** Solved

Put $L=b-a>0$. Each $L_p$ function here is integrable, so its indefinite integral is absolutely continuous and independent of the representative. Linearity follows from integration. At infinity, $|Jf(x)|\le L\|f\|_\infty$ and $f=1$ attains the norm $L$. At $p=1$, Tonelli gives

$$\|Jf\|_1\le\int_a^b(b-t)|f(t)|\,dt\le L\|f\|_1.$$

For $0<\delta<L$, let $f_\delta=\delta^{-1}\chi_{[a,a+\delta]}$. Its norm is one and its nonnegativity makes the first inequality an equality. Thus $\|Jf_\delta\|_1=L-\delta/2$, proving $\|J\|=L$.

For $1<p<\infty$, Hölder gives $|Jf(x)|\le(x-a)^{1/q}\|f\|_p$. Integrating its $p$th power gives $\|Jf\|_p^p\le L^p\|f\|_p^p/p$, since $p/q=p-1$. Hence $\|J\|\le Lp^{-1/p}<L$, proving the strict assertion as well. If $a=b$, the spaces are zero and the strict assertion requires the nondegenerate interval assumption.
