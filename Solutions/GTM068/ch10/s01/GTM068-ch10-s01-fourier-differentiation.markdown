# Section 10.1, Fourier differentiation verification

**Label:** Section 10.1, Fourier differentiation verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch10-s01-the-fourier-transformation-on-l-2-r-m.tex#L59)

For $f$ in the Schwartz space, every polynomial multiple $y^\alpha f(y)$ is integrable, since its absolute value is bounded by a constant times $(1+|y|)^{-m-1}$. The coordinate difference quotient of $e^{-ix\cdot y}$ has modulus at most $|y_j|$. Dominated convergence therefore permits differentiation inside the integral, and repeating this argument gives

```math
\partial_x^\alpha F_0f(x)=(2\pi)^{-m/2}\int e^{-ix\cdot y}(-iy)^\alpha f(y)\,dy.
```

Dominated convergence also proves continuity of each derivative. With $D_j=(1/i)\partial_j$ this becomes $D^\alpha F_0f=(-1)^{|\alpha|}F_0(M_\alpha f)$, explaining the sign in the text.
