# 7.10

**Label:** 7.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L113)

## Solution

Let $\alpha_1,\ldots,\alpha_{2g}$ be the reciprocal roots of the zeta numerator of $k_0$. Under extension of constants of degree $p^n$, the reciprocal roots become $\alpha_i^{p^n}$. Thus $h(k_n)=\prod_i(1-\alpha_i^{p^n})$. Fix an extension of $v_\ell$ to a splitting field. Each $\alpha_i$ is integral, and none is a root of unity because its complex absolute value is the square root of the constant-field cardinality.

If $v_\ell(\alpha_i)>0$, its factor always has valuation zero. Otherwise let $d$ be the multiplicative order of its residue. Positive valuation requires $d\mid p^n$. Unless $d$ is a power of $p$ this never occurs. When $d=p^r$, put $u=\alpha_i^{p^r}$. Then $u\equiv1$ in the residue field, and for every $j\ge0$ the factor $1+u^{p^j}+\cdots+(u^{p^j})^{p-1}$ reduces to $p\ne0$ since $\ell\ne p$. Factoring successive powers shows $v_\ell(1-u^{p^j})=v_\ell(1-u)$ for all $j$. Each factor's valuation is eventually constant, hence so is their finite sum $e_n$.
