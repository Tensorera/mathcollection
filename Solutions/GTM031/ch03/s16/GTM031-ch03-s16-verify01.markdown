# Chapter III, §16, verification that B is an o-endomorphism

**Label:** Chapter III, §16, verification that B is an o-endomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex05-exercises.tex#L360)

**Status:** Solved

Let $M=\bigoplus_i Rf_i$ with $\operatorname{Ann}(f_i)=(\delta_i)$ and suppose $\delta_i g_i=0$. Define $B(\sum_i x_i f_i)=\sum_i x_i g_i$. If two expressions represent the same element, each difference of coefficients belongs to $(\delta_i)$ by directness, hence annihilates $g_i$. Thus $B$ is well defined.

For $x=\sum x_i f_i$, $y=\sum y_i f_i$ and $a,b\in R$,

```math
 B(ax+by)=\sum_i(ax_i+by_i)g_i=aB(x)+bB(y).
```

This proves the endomorphism property. The same reasoning includes a free cyclic summand by taking $\delta_i=0$.
