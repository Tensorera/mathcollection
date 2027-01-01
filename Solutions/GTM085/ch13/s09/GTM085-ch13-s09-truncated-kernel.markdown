# 13.9.1(1) (the remainder in (13.9.5))

**Label:** 13.9.1(1) (the remainder in (13.9.5))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L26-L61)

The apparent singularities of $g(u)=\cot u-u^{-1}-(u-\pi)^{-1}-(u+\pi)^{-1}$ at $0,\pm\pi$ are removable because $\cot v=1/v+O(v)$ near zero and cotangent is $\pi$-periodic. Thus $g$ extends boundedly and continuously to the closed interval. Subtracting the displayed integrals for $j_n$ and $j$, the difference is supported in the moving interval $|t-x|<\varepsilon_n$. Both the bounded $g$ and the two shifted reciprocal kernels there are uniformly bounded for $\varepsilon_n<\pi$. Accordingly $|j_n(x)-j(x)|\leq C\int_{x-\varepsilon_n}^{x+\varepsilon_n}|f(t)|\,dt$, interpreted with periodic extension when necessary. Cauchy–Schwarz bounds this uniformly by $C(2\varepsilon_n)^{1/2}\|f\|_{L^2(dx)}$. Hence the convergence is uniform and also in $L^2$.

There is an endpoint convention issue in (13.9.2)–(13.9.5). A periodic truncation excludes points with circle distance below $\varepsilon_n$, including wrapped pieces near the endpoints. The displayed ordinary-interval formulas are literal for $x$ at least $\varepsilon_n$ from both endpoints. A direct global justification uses (13.9.4). Split its integral into $|t-x|\leq\pi$ and the two outer tails. On the central interval, $2/(t-x)-\cot((t-x)/2)$ is bounded and continuous after removing zero, so the same uniform small-interval estimate applies. The two tails have denominators of magnitude at least $\pi$ and are independent of truncation for $\varepsilon_n<\pi$. Thus the intended $L^2$ convergence follows globally from convergence of the periodically truncated Hilbert transforms. At line 61 the repeated expression $\tilde f_n\to\tilde f_n$ should have limit $\tilde f$.
