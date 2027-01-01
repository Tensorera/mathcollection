# Chapter 4 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L5-L35)

**Status:** Solved

Set $p=(\sum_k|\xi_k|^2)^{1/2}$ and $q=(\sum_k|\eta_k|^2)^{1/2}$. If either is zero, every product vanishes. Otherwise apply $2ab\le a^2+b^2$, a consequence of $(a-b)^2\ge0$, to $a=|\xi_k|/p$ and $b=|\eta_k|/q$. Summing gives

```math
\frac{2}{pq}\sum_k|\xi_k\eta_k|\le\sum_k\frac{|\xi_k|^2}{p^2}+\sum_k\frac{|\eta_k|^2}{q^2}=2.
```

Multiplication by $pq/2$ proves the Cauchy inequality.

Write $\|u\|=(\sum_k|u_k|^2)^{1/2}$. The scalar triangle inequality and the preceding bound give

```math
\|u+v\|^2\le\|u\|^2+2\sum_k|u_kv_k|+\|v\|^2\le(\|u\|+\|v\|)^2.
```

Taking square roots with $u=x-y$ and $v=y-z$ proves the triangle inequality for $d(x,y)=\|x-y\|$. Symmetry and nonnegativity follow from absolute values, and the sum of nonnegative squares vanishes exactly when every coordinate difference vanishes. Hence this is a metric. Restriction to real coordinates gives $|x_k-y_k|^2=(x_k-y_k)^2$, yielding the stated Euclidean formula.
