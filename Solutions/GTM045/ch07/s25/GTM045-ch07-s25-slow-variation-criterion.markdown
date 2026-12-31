# C. SLOW VARIATION CRITERION.

**Label:** C. SLOW VARIATION CRITERION.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch07-s25-regular-variation-and-domains-of-attraction.tex#L187)

**Status:** Solved

For the deferred sufficiency verification assume $h(x)\to c\in(0,\infty)$. For fixed $a>0$,

$$\frac{H(ax)}{H(x)}=\frac{h(ax)}{h(x)}\exp\left(\int_x^{ax}g(y)\frac{dy}{y}\right).$$

The absolute value of the integral is at most $|\log a|\sup_{y\ge\min(1,a)x}|g(y)|\to0$, and the prefactor tends to 1. This proves slow variation. The printed upper bound $c<\infty$ needs the positive-limit qualification. Otherwise $h(x)=1/x$, $g=0$ would give a counterexample.
