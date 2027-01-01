# Chapter 7 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L72)

**Status:** Solved

Write $B=\bigcup_nB_n$ with each $B_n$ measurable of finite measure. The measurable subset $A\cap B_n$ of the infinite atom has measure at most $\mu(B_n)<\infty$, so its measure must be zero by the defining property of $A$. Countable subadditivity yields $\mu(A\cap B)=0$.

An integrable $f$ has an everywhere measurable representative supported on a sigma-finite set by [Problem J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L62). The first conclusion shows that this representative vanishes almost everywhere on $A$. The same holds for $f$, because it differs only on a null set. Consequently $f=f\chi_{X\setminus A}$ almost everywhere and their integrals agree, giving $\int_X f\,d\mu=\int_{X\setminus A}f\,d\mu$.

If $A=\{x_0\}$ has infinite measure, no measurable null set can contain $x_0$. An almost-everywhere defined integrable function must therefore be defined there, and its almost-everywhere vanishing on that singleton forces $f(x_0)=0$.
