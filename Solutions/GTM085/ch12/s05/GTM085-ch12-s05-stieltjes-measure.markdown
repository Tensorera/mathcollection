# 12.5.10 (verification of (12.5.12))

**Label:** 12.5.10 (verification of (12.5.12))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s05-fourier-coefficients-and-fourier-series-of-distributions.tex#L186-L192)

Let $V$ be the total variation of $\phi$ on $[-\pi,\pi]$. For a continuous periodic $u$, each tagged Riemann–Stieltjes sum is bounded in absolute value by $V\|u\|_\infty$. Comparing with a refinement changes a sum by at most $V\omega_u(\delta)$ when the parent mesh is at most $\delta$, since the increments telescope on each parent interval. A common refinement proves the Cauchy criterion and hence existence of the integral.

Passing to limits gives the linear functional $F(u)=(2\pi)^{-1}\int_{-\pi}^{\pi}u\,d\phi$ with $|F(u)|\leq V\|u\|_\infty/(2\pi)$. Restricted to smooth periodic tests it is therefore a distribution of order at most zero, precisely a Radon measure in the stated convention. Taking $u=e_{-n}$ gives the Fourier–Stieltjes coefficient formula. Periodicity of the integrator is unnecessary because the periodic test function already identifies the endpoints.
