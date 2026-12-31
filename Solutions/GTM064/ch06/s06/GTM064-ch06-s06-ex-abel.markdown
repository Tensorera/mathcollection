# GTM064 · Chapter 6 · 6.6 (extended exercise on Abel summability)

- **Label:** 6.6 (extended exercise on Abel summability)
- **Statement:** [§6.6, line 19](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch06-s06-general-comments-on-summability-of-fourier-series.tex#L19), [§6.1](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch06-s01-uniform-and-mean-summability.tex#L1), [§6.2](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch06-s02-applications-and-corollaries-of-6-1-1.tex#L1), [§6.3](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch06-s03-more-about-pointwise-summability.tex#L1), [§6.4](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch06-s04-pointwise-summability-almost-everywhere.tex#L1) and [§6.5](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch06-s05-approximation-by-trigonometric-polynomials.tex#L1)
- **Status:** Solved

**Transfer of summability.** Put $w_N(r)=(1-r)^2(N+1)r^N$ for $0\le r<1$. These weights are nonnegative, sum to one, and the sum of any fixed finite initial segment tends to zero as $r\uparrow1$. For $f\in L^1$, absolute summability at each fixed $r$ gives

```math
A_rf=\sum_{N\ge0}w_N(r)\sigma_Nf.
```

Indeed the coefficient multiplying $\widehat f(n)e_n$ on the right is $(1-r)^2\sum_{N\ge|n|}(N+1-|n|)r^N=r^{|n|}$. Interchange is justified since $|\widehat f(n)|\le\|f\|_1$ and the sum of these nonnegative coefficient weights over $n$ is finite. The same identity applies to a numerical series with convergent Cesàro means, by twice summing its power series by parts. In that case boundedness of the means gives $s_N=O(N+1)$ and guarantees convergence inside the unit disk.

If $v_N\to v$ in any normed space, split $\sum w_N(v_N-v)$ into a fixed finite part and a tail where $\|v_N-v\|<\varepsilon$. The finite part tends to zero and the tail has norm at most $\varepsilon$. The scalar argument also preserves divergence to positive infinity for real sequences by an eventual lower bound. Consequently all the Cesàro convergence conclusions of §§6.1–6.4 transfer to Abel means. This gives $L^p$ convergence for $1\le p<\infty$, uniform convergence for continuous functions, and convergence at symmetric-limit points and the points satisfying (6.4.4), hence almost everywhere. On a set of uniform convergence in §6.3, the same argument uses the supremum distance there. For $C^k$ functions, differentiation commutes with the means through order $k$ by integration by parts and absolute convergence for fixed $r$, so each specified derivative converges uniformly.

**Uniqueness and integral identities.** If Abel means of a trigonometric series converge in $L^1$ to $f$, coefficient extraction gives $r^{|n|}c_n\to\widehat f(n)$ and hence $c_n=\widehat f(n)$. Here the usual Abel means are defined by a power series converging for every $r<1$, which permits coefficient extraction at fixed radius by using a larger interior radius. Conversely the transfer above gives the $L^1$ limit for Fourier coefficients. If the series is known to be Fourier–Lebesgue and has an almost everywhere Abel sum, the almost everywhere result identifies that sum with its integrable representative. For $f\in L^1$, $g\in L^\infty$, the $L^1$ limit paired with $g$ yields $\int fg\,d\mu=\lim_{r\uparrow1}\sum_n r^{|n|}\widehat f(n)\widehat g(-n)$, with $d\mu=dx/(2\pi)$. Integrating over intervals or pairing with smooth functions gives the corresponding integral conclusions. Abel means at fixed radius are uniform limits of trigonometric polynomials, so the uniform approximation consequences also follow.

**Majorants and exceptional sets.** The weight identity gives $A^*f=\sup_{0\le r<1}|A_rf|\le\sup_N|\sigma_Nf|$ pointwise. Thus all the majorant bounds (6.4.9)–(6.4.13) transfer with the same constants, and the supremum is lower semicontinuous because each $A_rf$ is continuous. The nonnegative functions constructed in §6.4.8 have Cesàro means tending to positive infinity on the specified null set, so the divergence transfer gives the same assertion for Abel means.

**Approximation rates.** Write $t=1-r$ for the scale corresponding to $1/N$. For $r\ge1/2$ and $|y|\le\pi$, the identity $1-2r\cos y+r^2=t^2+4r\sin^2(y/2)$ yields $0\le P_r(y)\le Ct/(t^2+y^2)$. Its normalized mass is one by the geometric series. Consequently

```math
\|A_rf-f\|_\infty\le C\left[t^{-1}\int_0^t\Omega_\infty f(y)\,dy+t\int_t^\pi\frac{\Omega_\infty f(y)}{y^2}\,dy\right].
```

Under §6.5.3's assumptions $\omega$ is increasing and $\omega(y)/y^a$ decreasing for some $0<a<1$. The first integral is $O(\omega(t))$ after its prefactor, while the second is bounded by a constant times $t\omega(t)t^{-a}\int_t^\pi y^{a-2}\,dy=O(\omega(t))$, extending the modulus constantly beyond its original interval if necessary. For a little-oh assumption, use an arbitrarily small constant on $y<\delta$ and $O(t)$ on the remainder. Since $\omega(t)\ge c_0t^a$ for a fixed positive reference value of the nonzero modulus, $t=o(\omega(t))$. The identically zero case gives constants. This proves both rate assertions at Abel scale.

There is no universal norm-convergence rate tending to zero on all of $C$ or a finite $L^p$. For each fixed $r<1$, the operator $\mathrm{Id}-A_r$ has norm at least $\sup_n(1-r^{|n|})=1$ by testing exponentials. Uniform boundedness applied along any prescribed sequence of radii tending to one rules out such a rate. Moreover $\|f-A_rf\|_1=o(1-r)$ implies $(1-r^{|n|})|\widehat f(n)|=o(1-r)$ for each fixed $n$. Division and passage to the limit force all nonconstant coefficients to vanish. The same conclusion follows under the stronger uniform norm hypothesis.

**Scope.** The summability statements and their natural scale estimates transfer as above. A fixed Abel mean generally has infinitely many frequencies, so statements using the finite degree of a Fejér polynomial require truncating the absolutely convergent Abel expansion. For example, the literal assertion $A_rf\in T_N$ for fixed $N$ would fail for $f=e_{N+1}$ and $0<r<1$.
