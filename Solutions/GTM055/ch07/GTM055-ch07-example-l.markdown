# Chapter 7 · Example L.

**Label:** Example L.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L428-L436) · [Sum of integrals](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L223-L229)

**Status:** Solved

For measurable $E$ define $\mu(E)=\sup_{F\subseteq\Gamma,\ F\text{ finite}}\sum_{\gamma\in F}\mu_\gamma(E)$. This is nonnegative and vanishes at the empty set. If $E_n$ are disjoint measurable sets, put $a_{\gamma n}=\mu_\gamma(E_n)$. Both iterated sums of these nonnegative numbers equal the supremum of their finite rectangular sums. Indeed for a fixed finite set of outer indices one may approximate all the inner sums simultaneously by finite sums, taking the union of the finitely many chosen inner index sets. This remains true when some sum is infinite, by approximating arbitrarily large finite bounds. Consequently

```math
\mu\left(\bigcup_n E_n\right)=\sum_\gamma\sum_n a_{\gamma n}=\sum_n\sum_\gamma a_{\gamma n}=\sum_n\mu(E_n).
```

This proves directly that the indexed sum is a measure, without any countability assumption on $\Gamma$.

For the integral constructed in Example E, $\chi_E$ belongs to the common summable domain precisely when each $\mu_\gamma(E)$ is finite and their sum is finite, equivalently when $\mu(E)<\infty$. In that case $L(\chi_E)=\sum_\gamma L_\gamma(\chi_E)=\sum_\gamma\mu_\gamma(E)$. Otherwise formula (6) assigns infinite measure. Thus the directly constructed measure is exactly the one associated with the sum integral.
