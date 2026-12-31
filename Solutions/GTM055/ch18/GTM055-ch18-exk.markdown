# Chapter 18 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L85-L91)

**Status:** Solved

Take $t_0=a$. Since $f(t)=f(a)+\int_a^t f'(s)\,ds$, integration against $\zeta$ gives

$$\int f\,d\zeta=\zeta([a,b])f(a)+\int_a^b f'(s)\zeta([s,b])\,ds.$$

The interchange is justified by Fubini, since the absolute integral with respect to Lebesgue measure and $|\zeta|$ is at most $(b-a)\|f'\|_\infty\|\zeta\|$. The tail function $s\mapsto\zeta([s,b])$ is Borel measurable by continuity from above along increasing lower endpoints and bounded by $\|\zeta\|$. Therefore the answer is $\alpha=\zeta([a,b])$ and $d\xi(s)=\zeta([s,b])\,ds$. Uniqueness follows from Problem J.

For any other fixed $t_0$, replace $f(a)$ by $f(t_0)-\int_a^{t_0}f'(s)\,ds$. The density becomes $\zeta([s,b])-\zeta([a,b])\chi_{[a,t_0]}(s)$ up to Lebesgue-null changes. This gives the coefficient measure for every choice of base point.
