# 12.

**Label:** 12.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ex02-exercises.tex#L103)

The inequality as printed is false. Take $I=\{0\}$, $\alpha=2$ and $A_0=\{0,1\}$. The union has cardinal 2, while $|I|^\alpha=1^2=1$.

A generally valid bound is $|\bigcup_i A_i|\le |I|\alpha$. To prove it, choose a representative $D$ of $\alpha$ and bijections $f_i:A_i\to D$ by Choice. Well order $I$ and send each element $x$ of the union to $(i,f_i(x))$ for the first index $i$ containing it. Equal images force the same index and then the same element. This also proves the empty-union case.

For completeness, the printed exponential bound holds if $|I|\ge2$. When $\alpha=0$ the union is empty. For $\alpha>0$, constant functions give $|I|\le |I|^\alpha$ and characteristic functions of singletons using two values give $\alpha\le |I|^\alpha$. If either cardinal is infinite, Theorem 8.11 bounds their product by their maximum. For finite $k=|I|\ge2$ and $n=\alpha\ge1$, induction gives $n\le2^{n-1}\le k^{n-1}$, so $kn\le k^n$. Thus the counterexample identifies a genuine missing restriction.
