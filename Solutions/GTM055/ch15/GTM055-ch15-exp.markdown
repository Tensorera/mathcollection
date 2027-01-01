# Chapter 15 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L196)

**Status:** Solved

Let $C=1+\sup_\lambda\|x_\lambda\|+\|x\|$. By linearity the assumed convergence holds for every $g\in\operatorname{span}M$. Given $f\in E^*$ and $\varepsilon>0$, choose such a $g$ with $\|f-g\|<\varepsilon/(2C)$ using norm density. Then $|f(x_\lambda-x)|\leq C\|f-g\|+|g(x_\lambda-x)|<\varepsilon$ eventually. Thus the net converges weakly to $x$.

For the second assertion let $C=1+\sup_\lambda\|f_\lambda\|+\|f\|$. Convergence again extends by linearity to the algebraic span of the given set. For arbitrary $x\in E$ choose $y$ in that span with $\|x-y\|<\varepsilon/(2C)$. Then $|(f_\lambda-f)(x)|\leq C\|x-y\|+|(f_\lambda-f)(y)|<\varepsilon$ eventually. This proves convergence at every $x$, which is weak-star convergence.
