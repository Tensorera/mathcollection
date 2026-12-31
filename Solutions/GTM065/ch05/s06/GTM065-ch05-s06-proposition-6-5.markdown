# Proposition 6.5 — upper semicontinuity of Hodge numbers

**Label:** Proposition 6.5 — upper semicontinuity of Hodge numbers

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s06-the-hodge-riemann-bilinear-relations-on-a-kahler-manifold.tex#L348)

Use Proposition 6.4 to identify nearby fibres smoothly with one compact manifold $M$. Their complex structures vary smoothly. The bundles of $(p,q)$-forms are smooth subbundles of the fixed complex exterior bundle depending smoothly on the parameter. Orthogonal projection from the central bundle to these subbundles is invertible for nearby parameters, uniformly on $M$ by compactness. Choose a smooth family of Hermitian metrics. Under these identifications the Dolbeault Laplacians $A_t$ form a continuous family of bounded operators $H^2(M,E)\to L^2(M,E)$ on fixed Sobolev spaces, by smooth dependence of their coefficients.

Let $K=\ker A_{t_0}$. On the $L^2$-orthogonal complement of $K$ the elliptic estimate and spectral gap of $A_{t_0}$ give $\|u\|_{H^2}\le C\|A_{t_0}u\|_{L^2}$. For $u\in\ker A_t\cap K^\perp$ this yields $\|u\|_{H^2}\le C\|A_{t_0}-A_t\|\|u\|_{H^2}$. The factor is less than one near $t_0$, forcing $u=0$. Projection to $K$ is therefore injective on $\ker A_t$. Elliptic regularity and harmonic representation identify these kernel dimensions with the Hodge numbers, proving $h_t^{p,q}\le h_{t_0}^{p,q}$ locally.
