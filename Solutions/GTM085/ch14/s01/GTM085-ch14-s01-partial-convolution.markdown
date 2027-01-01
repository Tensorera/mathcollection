# 14.1.14 (partial sums as convolutions)

**Label:** 14.1.14 (partial sums as convolutions)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch14-s01-harmonic-analysis-on-the-cantor-group.tex#L246-L256)

For $f\in L^1(\mathcal C)$ the Paley polynomial is bounded, and its expansion is finite. Thus

```math
(P_N*f)(\omega)=\int\sum_{\zeta\in\mathcal A_N}\zeta(\omega\phi)f(\phi)\,d\lambda(\phi)=\sum_{\zeta\in\mathcal A_N}\zeta(\omega)\widehat f(\zeta)=s_Nf(\omega).
```

The second equality uses multiplicativity and the reality of each character. Since $P_N=2^{2N+1}1_{\mathcal C_N}$, this also identifies the sum with the average of $f$ on $\omega\mathcal C_N$.
