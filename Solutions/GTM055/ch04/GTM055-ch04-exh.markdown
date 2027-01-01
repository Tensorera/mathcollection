# Chapter 4 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L120)

**Status:** Solved

The restriction in line 120 is typeset with $A=f$ inside the subscript. The intended condition is $\widetilde f|_A=f$.

For $x\in X$ choose $a_n\in A$ with $a_n\to x$. This sequence is Cauchy, so uniform continuity makes $f(a_n)$ Cauchy. Completeness of $Y$ gives a limit, which we define to be $\widetilde f(x)$. For another choice $b_n\to x$, the distances $\rho(a_n,b_n)$ tend to zero. Uniform continuity gives $\sigma(f(a_n),f(b_n))\to0$, so the limits coincide. Constant sequences show agreement with $f$ on $A$.

Given $\varepsilon>0$, choose $\delta>0$ giving image distances below $\varepsilon/2$ whenever two points of $A$ have distance below $\delta$. If $\rho(x,y)<\delta/3$, approximating sequences for $x,y$ eventually have mutual distance below $\delta$. Passing to their image limits gives $\sigma(\widetilde f(x),\widetilde f(y))\le\varepsilon/2<\varepsilon$. Thus the extension is even uniformly continuous. Every continuous extension must take the same limits along the approximating sequences, proving uniqueness.
