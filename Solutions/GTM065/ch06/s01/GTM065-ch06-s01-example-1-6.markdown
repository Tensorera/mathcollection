# Example 1.6 — Hodge complex tori and Riemann matrices

**Label:** Example 1.6 — Hodge complex tori and Riemann matrices

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s01-hodge-manifolds.tex#L72)

Let $\Omega$ have the lattice generators as columns. The real-linear map $\mathbf R^{2n}\to\mathbf C^n$ given by these columns is invertible. A constant positive Hermitian matrix $H$ gives a translation-invariant Kähler form $\omega_H=(i/2)\sum h_{jk}dz_j\wedge d\bar z_k$. Its alternating matrix on the lattice is $Q=(i/2)(\Omega^tH\bar\Omega-\bar\Omega^t\bar H\Omega)$. This form is nondegenerate because $\omega_H(v,Jv)>0$ for $v\ne0$. The periods over the coordinate two-tori are exactly the entries of $Q$, so $\omega_H$ is integral exactly when $Q$ has integer entries.

Writing $A=Q^{-1}$, inversion of the big period matrix identity gives the equivalent Riemann conditions $\Omega A\Omega^t=0$ and $-i\Omega A\bar\Omega^t>0$. Conversely those conditions reconstruct a positive $H$ and thus a Hodge form. Any Hodge form on the torus can be averaged over translations without changing its cohomology class, so this criterion also detects nonconstant-coefficient metrics. The first line of (1.3) must have $\Omega^t$ in place of $\bar\Omega^t$. With the printed conjugate it contradicts the positivity condition on the next line.
