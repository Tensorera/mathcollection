# Section 7.2, Example 3, spectral integral

**Label:** Section 7.2, Example 3, spectral integral

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s02-integration-with-respect-to-a-spectral-family.tex#L452) · [Example 3](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s02-integration-with-respect-to-a-spectral-family.tex#L88)

Use the right-continuous representative $E(t)=\sum_{\lambda_j\le t}P_j$ required by (7.11). The strict threshold in the earlier display instead selects a left-continuous representative. The continuation also alternates $F$ and $E$ for this family.

For each $f$, $\|E(t)f\|^2=\sum_{\lambda_j\le t}\|P_jf\|^2$, so its Stieltjes measure is the atomic measure $\rho_f=\sum_j\|P_jf\|^2\delta_{\lambda_j}$. Every scalar function agrees almost everywhere for this measure with its countably supported Borel representative $\sum_ju(\lambda_j)\mathbf1_{\{\lambda_j\}}$. Thus it is measurable in the completed scalar measures. The square-integrability criterion becomes

```math
\int |u|^2\,d\rho_f=\sum_j|u(\lambda_j)|^2\|P_jf\|^2<\infty.
```

For the finite truncations of the supported representative the spectral integral acts as $\sum_{j\le N}u(\lambda_j)P_jf$ since each singleton has projection $P_j$. On the indicated domain, the omitted terms have squared norm equal to the tail of the displayed sum. The truncations therefore converge both in scalar $L^2(\rho_f)$ and in their vector integrals, giving $\widehat E(u)f=\sum_ju(\lambda_j)P_jf$ with exactly the asserted domain.
