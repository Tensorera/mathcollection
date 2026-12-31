# Section 8.5, Theorem 8.32(c) formal adjoint verification

**Label:** Section 8.5, Theorem 8.32(c) formal adjoint verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch08-s05-analytic-vectors-and-tensor-products-of-self-adjoint-operators.tex#L162)

Take $x_j\in D(T_j)$ and $y_j\in D(T_j^*)$. The tensor inner product gives

```math
\langle T_1x_1\otimes T_2x_2,y_1\otimes y_2\rangle
=\prod_{j=1}^2\langle x_j,T_j^*y_j\rangle
=\langle x_1\otimes x_2,T_1^*y_1\otimes T_2^*y_2\rangle.
```

Replacing either factor by the identity and adding the two resulting identities gives the formal adjoint formula for $B$. Sesquilinearity extends both identities to finite sums. The domain tensors are dense because each factor domain is dense. Consequently the two formal adjoints are restrictions of the actual adjoints. When $T_j\subset T_j^*$ the original operators are restrictions of these formal adjoints and hence symmetric.
