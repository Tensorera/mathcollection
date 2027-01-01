# 16.9.2(ii)

**Label:** 16.9.2(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s09-absolute-multipliers.tex#L8)

If $\varphi\in\ell^2$, Cauchy–Schwarz and Plancherel give $\sum_n|\varphi(n)\widehat f(n)|\leq\|\varphi\|_2\|f\|_2\leq\|\varphi\|_2\|f\|_\infty$ for every $f\in C$.

Conversely, the closed graph theorem applied to $f\mapsto\varphi\widehat f$ from $C$ to $\ell^1$ gives $\sum_n|\varphi(n)\widehat f(n)|\leq C_0\|f\|_\infty$. For a finite set $J$ and signs $\varepsilon_n$, the functional $f\mapsto\sum_{n\in J}\varepsilon_n\varphi(n)\widehat f(n)$ therefore has norm at most $C_0$. Its density is $\sum_{n\in J}\varepsilon_n\varphi(n)e_{-n}$, whose $L^1$ norm is consequently at most $C_0$ by Riesz representation.

Take independent random signs, average the last bound and apply the lower Khintchine inequality pointwise. Since $|e_{-n}|=1$, this gives $c(\sum_{n\in J}|\varphi(n)|^2)^{1/2}\leq C_0$ with an absolute $c>0$. Exhausting the integers with finite sets proves $\varphi\in\ell^2$.
