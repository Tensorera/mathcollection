# Chapter 19 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L165-L171)

**Status:** Solved

For finite $D\subset\Gamma$ put $g_D=\sum_{\gamma\in D}f_\gamma$. For each $x\in E$, scalar summability implies absolute summability, so $\sup_D|g_D(x)|\le\sum_\gamma|f_\gamma(x)|<\infty$. Since $E$ is Banach, uniform boundedness gives $C=\sup_D\|g_D\|<\infty$. Define $f(x)=\lim_Dg_D(x)$. Taking limits proves linearity and $|f(x)|\le C\|x\|$. Thus $f\in E^*$ and the asserted weak-star sum exists. It is unique by pointwise equality.

For a weakly summable family $x_\gamma$ in $E$, the canonical images $j(x_\gamma)$ are weak-star summable in $(E^*)^*$, since $j(x_\gamma)(h)=h(x_\gamma)$ for $h\in E^*$. Applying the first result to $E^*$ gives a sum $F\in E^{**}$. Reflexivity supplies $x\in E$ with $F=j(x)$, so $\sum_\gamma h(x_\gamma)=h(x)$ for all $h\in E^*$.
