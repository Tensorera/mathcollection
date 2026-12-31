# Theorem 7.32, direct sum spectral families

**Label:** Theorem 7.32, direct sum spectral families

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s05-the-spectral-theorem-for-normal-operators.tex#L270) · [Theorem 7.32](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s05-the-spectral-theorem-for-normal-operators.tex#L220)

Write $x=\bigoplus_nx_n$ in the decomposition used in the proof. Since $\|E_n(t)x_n\|\le\|x_n\|$, the partial sums of the embedded component operators converge strongly to the bounded operator $E(t)x=\bigoplus_nE_n(t)x_n$. The same holds for $F(s)$ and $G(z)$. Each direct sum of orthogonal projections is an orthogonal projection by testing the adjoint and idempotence componentwise. Monotonicity follows from the coordinate orders.

For $t_k\downarrow t$,

```math
\|(E(t_k)-E(t))x\|^2=\sum_n\|(E_n(t_k)-E_n(t))x_n\|^2\longrightarrow0
```

by coordinate right continuity and domination by $4\|x_n\|^2$. Applying the same summable domination to limits at positive and negative infinity gives the two endpoint conditions. The identical proof works for $F$. Finally, on the $n$th summand $E(t)F(s)$ acts as $E_n(t)F_n(s)=F_n(s)E_n(t)=G_n(t+is)$. Equality of every component gives $E(t)F(s)=F(s)E(t)=G(t+is)$ on all of $H$.
