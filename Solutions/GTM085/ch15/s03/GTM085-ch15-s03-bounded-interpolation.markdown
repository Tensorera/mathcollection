# 15.3.2(1)

**Label:** 15.3.2(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L91-L103)

Extend $\phi\in\ell^2(E)$ by zero. For $g\in L_E^1$, (15.3.2) and Parseval give $\|\widehat g\|_2\leq\sqrt2B\|g\|_1$. Thus $L(g)=\sum\widehat g(n)\phi(n)$ converges absolutely by Cauchy–Schwarz and satisfies $|L(g)|\leq\sqrt2B\|\phi\|_2\|g\|_1$. Hahn–Banach extends this functional to $L^1$ with the same bound. Duality and reflection supply $f\in L^\infty$ with $L(g)=\int g(x)f(-x)\,dm(x)$ and $\|f\|_\infty\leq\sqrt2B\|\phi\|_2$.

For $n\in E$, taking $g=e_n$ gives $\phi(n)=\int e^{inx}f(-x)\,dm(x)=\widehat f(n)$. Conversely every bounded function lies in $L^2$ on the normalized circle, so its coefficient restriction belongs to $\ell^2(E)$. This proves the bounded interpolation equality.
