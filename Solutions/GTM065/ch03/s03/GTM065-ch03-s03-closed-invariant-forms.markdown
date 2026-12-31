# Theorem 3.2(a) — equation (3.3) and closedness

**Label:** Theorem 3.2(a) — equation (3.3) and closedness

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L99)

Expand each $A_j$ in constant matrix units with scalar form coefficients. The values of the multilinear form $F$ on these units are constants. Differentiating each summand therefore differentiates its exterior product only. In the term differentiating $A_j$, the differential crosses the preceding forms and contributes $(-1)^{\sum_{i<j}\deg A_i}$. This is exactly (3.3).

Apply the formula with every entry equal to the curvature $\Theta$. All degrees are two, so every sign is positive. By the Bianchi identity $d\Theta=[\Theta,\theta]$, giving $dF(\Theta,\ldots,\Theta)=\sum_jF(\Theta,\ldots,[\Theta,\theta],\ldots,\Theta)$. Equation (3.2) with $B=\theta$ has all signs positive here and makes this sum zero. Since the invariant form is globally defined, local closedness proves (a). The degree-zero polynomial gives a constant form and satisfies the same conclusion.
