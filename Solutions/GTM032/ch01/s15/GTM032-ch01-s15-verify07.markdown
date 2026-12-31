# Chapter I, §15 — Cyclic norm criterion

**Label:** Chapter I, §15, verification of the cyclic norm criterion

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch15-galois-cohomology.tex#L151) · [Equation (67)](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch15-galois-cohomology.tex#L134)

**Status:** Solved

For a cyclic group of order $n>1$, suppose $\alpha=N_{P/\Phi}(\gamma)$ with $\gamma\ne0$. Set $b_i=\prod_{k=0}^{i-1}\gamma^{g^k}$ for all $i\ge0$. Then $b_0=1$, $b_{i+n}=\alpha b_i$, and $b_i^{g^j}b_j=b_{i+j}$. Choosing $\gamma_{g^i}=b_i$ for $0\le i<n$ gives

```math
\gamma_{g^{i+j}}^{-1}\gamma_{g^i}^{g^j}\gamma_{g^j}=b_{[i+j]}^{-1}b_{i+j}=\alpha^{\lfloor(i+j)/n\rfloor},
```

which is exactly (68), proving $\mu\sim1$.

Conversely (67) forces $\gamma_1=1$ and, for $i<n-1$, $\gamma_{g^{i+1}}=\gamma_{g^i}^{g}\gamma_g$. The superscript $g$ is missing in the recurrence on line 151. Induction gives $\gamma_{g^i}=b_i$ with $\gamma=\gamma_g$, and the final wrapped product gives $\alpha=b_n=N(\gamma)$. For $n=1$ the only factor set (68) is identically one and the norm is the identity, so the criterion still holds.
