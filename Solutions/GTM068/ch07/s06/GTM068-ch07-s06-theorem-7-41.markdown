# Section 7.6, Theorem 7.41 proof

**Label:** Section 7.6, Theorem 7.41 proof

**Status:** Solved

[Details left to the reader](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s06-one-parameter-unitary-groups.tex#L400)

Subtract lower bounds from $T,S$ to make them nonnegative. Both sides acquire the same scalar factor, so it suffices to prove this case. Write $C=T+S$, $F(h)=e^{-hT}e^{-hS}$ and $V(h)=e^{-hC}$ for $h\geq0$. These are contractions. On $D(C)$, spectral differentiation at zero gives $h^{-1}(F(h)-I)f\to-Cf$ by expanding the product difference, and the same limit for $V$. Hence $Q_h=h^{-1}(F(h)-V(h))$ tends pointwise to zero there.

The maps $T,S$ from $D(C)$ with its graph norm to $H$ are bounded by the closed graph theorem. The estimate $\|(e^{-hT}-I)f\|\leq h\|Tf\|$ and its analogues give a uniform graph-norm bound for $Q_h$. For $f\in D(C)$ the orbit $\{V(s)f:0\leq s\leq t\}$ is graph-norm compact by continuity of $V(s)f$ and $V(s)Cf$. A finite net therefore gives uniform convergence of $Q_h$ to zero on this orbit.

With $h=t/n$, telescoping yields

```math
\|(F(h)^n-V(t))f\|\leq t\sup_{0\leq s\leq t}\|Q_hV(s)f\|\longrightarrow0.
```

Density of $D(C)$ and contractivity extend the limit to every vector. Restoring the lower bounds proves the formula.
