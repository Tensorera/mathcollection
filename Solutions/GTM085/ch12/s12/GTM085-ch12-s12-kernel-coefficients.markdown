# 12.12.1 (verification of (12.12.2) and (12.12.3))

**Label:** 12.12.1 (verification of (12.12.2) and (12.12.3))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s12-capacities-and-beurling-s-problem.tex#L16-L31)

Let $a=\alpha/2\in(0,1/2)$ and $b_n=\widehat K_\alpha(n)$. The kernel is real, even and integrable, so $b_{-n}=b_n$ and $b_0>0$. For $0<x<2\pi$, $K'_\alpha(x)=-a\cot(x/2)K_\alpha(x)$. Since $(e^{ix}-1)\cot(x/2)=i(e^{ix}+1)$, we get

```math
(e^{ix}-1)K'_\alpha(x)=-ia(e^{ix}+1)K_\alpha(x).
```

Multiply by $e^{-inx}$ and integrate over a period, first omitting small intervals at the ends. Integration by parts is legitimate in the limit because $(e^{ix}-1)K_\alpha(x)$ tends to zero at both ends like distance to the endpoint raised to $1-\alpha$. The resulting equation is $i(n-1)b_{n-1}-in b_n=-ia(b_{n-1}+b_n)$, so

```math
b_n=\frac{n-1+a}{n-a}b_{n-1}\quad(n\geq1).
```

Every ratio is positive. Iteration gives $b_n=b_0\Gamma(1-a)\Gamma(n+a)/(\Gamma(a)\Gamma(n+1-a))$. The gamma-ratio asymptotic from Stirling's formula gives $b_n\sim C_\alpha n^{2a-1}$ with $C_\alpha=b_0\Gamma(1-a)/\Gamma(a)>0$. Evenness proves the claimed asymptotic in both directions.
