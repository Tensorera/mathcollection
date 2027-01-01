# Chapter 14 · Proposition 14.9.

**Label:** Proposition 14.9.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L659-L661)

**Status:** Solved

Write $h(t)=t/(1+t)$ and $q(x)=\sum_{n\geq1}2^{-n}h(\sigma_n(x))$. Since $2^{-n}h(\sigma_n(x))\leq q(x)$ and $h$ has continuous inverse at zero, a $q$-Cauchy sequence is Cauchy for every $\sigma_n$. Conversely, given $\varepsilon>0$, choose $N$ with $2^{-N}<\varepsilon/2$. For sufficiently large $j,k$ all the finitely many $\sigma_n(x_j-x_k)$ with $n\leq N$ are below $\varepsilon/2$. The initial weighted sum is therefore below $\varepsilon/2$ and the tail is at most $2^{-N}$. This proves the reverse Cauchy implication.

The same estimates with $x_k$ replaced by a fixed vector show that convergence in $q$ equals simultaneous convergence in all the pseudonorms. Since their separating sequence already makes the topology metrizable and locally convex, the Fréchet condition is precisely convergence in $E$ of every sequence Cauchy for all the pseudonorms.
