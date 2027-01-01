# 13.9.2(4) (growth of the conjugate-function norm)

**Label:** 13.9.2(4) (growth of the conjugate-function norm)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L466-L499)

For $f\in C(T)$ the preceding exponential integrability result holds for every $\lambda>0$. Since $s^pe^{-\lambda s}\leq(p/(e\lambda))^p$ for $s\geq0$, we obtain

```math
\frac{\|\tilde f\|_p}{p}\leq\frac1{e\lambda}\left(\int e^{\lambda|\tilde f|}\,dm\right)^{1/p}.
```

Taking the limsup as $p\to\infty$ and then letting $\lambda\to\infty$ proves (13.9.30).

A uniform estimate $\|Tf\|_p\leq p\varepsilon_p\|f\|_p$ on continuous functions with $\varepsilon_p\to0$ would extend by density and boundedness of $T$ on each finite $L^p$ to every bounded $f$. The exponential-series argument would then bound the $k$th term for $k\geq2$ by $(e\lambda\varepsilon_k\|f\|_\infty)^k$, producing exponential integrability for every $\lambda$.

For a concrete contradiction take $f=1_{(0,\pi)}$. Direct integration of the principal-value cotangent kernel gives $Tf(x)=\pi^{-1}\log|\tan(x/2)|$ away from the endpoints. Thus near zero $e^{\lambda|Tf|}$ is comparable to $|x|^{-\lambda/\pi}$ and fails to be integrable for $\lambda\geq\pi$. Hence $\|T\|_{p,p}$ is not $o(p)$ at infinity.

Finally on polynomials the multiplier $-i\operatorname{sgn}n$ gives $\int(Tf)\overline g\,dm=-\int f\overline{Tg}\,dm$. Density and boundedness extend this to conjugate $L^p,L^{p'}$ pairs. Duality yields $\|T\|_{p,p}=\|T\|_{p',p'}$. Since $p'=p/(p-1)$, an $o((p-1)^{-1})$ bound as $p\downarrow1$ would give $o(p')$ at infinity, the contradiction just established.
