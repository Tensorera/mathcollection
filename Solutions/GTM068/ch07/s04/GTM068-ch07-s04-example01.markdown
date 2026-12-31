# Section 7.4, Example 1

**Label:** Section 7.4, Example 1

**Status:** Solved

[Proof left to the reader](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s04-spectra-of-self-adjoint-operators.tex#L349)

For multiplication by the identity on the displayed direct sum, a Borel spectral projection multiplies each coordinate by $\mathbf1_B$. Thus for $f=(f_p,f_{sc},f_{ac})$ the scalar measure is

```math
\rho_f=|f_p|^2\rho_p+|f_{sc}|^2\rho_{sc}+|f_{ac}|^2\rho_{ac}.
```

The first term is concentrated on a countable set $A$, the second has no atoms and is concentrated on the specified null set $N$, and the third is absolutely continuous. These three measures are mutually singular, since the second may be concentrated on $N\setminus A$ and the third gives zero mass to $N\cup A$. The total mass of each term is the squared norm of its component.

A scalar measure is purely atomic exactly when the second and third terms vanish, so $H_p$ is the first summand. It is continuous exactly when the first term vanishes, giving $H_c$ as the last two summands. It is singular continuous exactly when only the second term can remain, and absolutely continuous exactly when only the third can remain. Finally it is singular exactly when the third term vanishes, giving $H_s=H_p\oplus H_{sc}$. Each identification includes zero components and follows from the displayed positive-measure decomposition without any cancellation.
