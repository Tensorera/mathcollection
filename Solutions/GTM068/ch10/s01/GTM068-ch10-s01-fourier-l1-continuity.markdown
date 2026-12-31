# Section 10.1, integrable Fourier transform continuity verification

**Label:** Section 10.1, integrable Fourier transform continuity verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch10-s01-the-fourier-transformation-on-l-2-r-m.tex#L201)

For either sign in the Fourier kernel, absolute integration gives $|(2\pi)^{-m/2}\int e^{\pm ix\cdot y}f(y)\,dy|\leq(2\pi)^{-m/2}\|f\|_1$. The difference of the transforms at $x+h$ and $x$ is bounded uniformly in $x$ by

```math
(2\pi)^{-m/2}\int |e^{\pm ih\cdot y}-1|\,|f(y)|\,dy.
```

The integrand converges pointwise to zero and is bounded by $2|f|$. Dominated convergence proves uniform continuity of both $F_1f$ and $\widetilde F_1f$.
