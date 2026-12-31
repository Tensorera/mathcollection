# Chapter 19 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L338-L368)

**Status:** Solved

**(i)** We have $j(x_m)(\alpha_n)=\alpha_n(x_m)=\delta_{nm}$. For finite $D$, evaluation at $x$ gives $(\widetilde E_Df)(x)=\sum_{n\in D}f(x_n)\alpha_n(x)=f(E_Dx)$, so $\widetilde E_D=E_D^*$. By R, $C=\sup_D\|E_D\|<\infty$, and the same bound holds for the adjoints. For $\varphi\in E^{**}$ every finite subsum of $b_n=f(x_n)\varphi(\alpha_n)$ has modulus at most $C\|f\|\|\varphi\|$, since it equals $\varphi(\widetilde E_Df)$. Splitting real and imaginary parts into positive and negative parts on each finite set yields $\sum_n|b_n|\le4C\|f\|\|\varphi\|$, proving (10).

**(ii)** For every subsequence the corresponding partial sums of $\sum_n f(x_n)\alpha_n$ are weakly Cauchy by (10), which gives absolute convergence after applying each $\varphi\in E^{**}$. Weak sequential completeness supplies a weak limit in $E^*$ for each subseries. By L and F the series is unconditionally norm convergent. Write its sum as $g$. For each $x\in E$, $g(x)=\lim_N f(\sum_{n=0}^N\alpha_n(x)x_n)=f(x)$, so $g=f$. Any indexed representation of $f$ by the $\alpha_n$ has coefficient $f(x_m)$ at $m$ by evaluation at $x_m$. Thus $A$ is an indexed basis of $E^*$.

**(iii)** For separable infinite-dimensional $E$, T makes any indexed basis countably infinite. Enumerate it and apply (ii). The resulting countable indexed basis of $E^*$ has dense finite span, whose rational complex combinations form a countable dense set. Hence $E^*$ is separable and has an indexed basis. The finite-dimensional case follows directly from the dual basis construction.
