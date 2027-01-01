# Chapter VII, §8, verification of the scalar multiplication axioms

**Label:** Chapter VII, §8, verification of the scalar multiplication axioms

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch08-extension-of-the-field-of-a-vector-space.tex#L17)

**Status:** Solved

Let $P/\Phi$ be the field extension and $V_P=P\otimes_\Phi V$. Multiplication by $a\in P$ on the first factor is $\Phi$-linear, so its tensor product with the identity defines an additive endomorphism of $V_P$. On $z=\sum_i\rho_i\otimes x_i$ this is $az=\sum_i a\rho_i\otimes x_i$.

For $a,b\in P$ the field laws give

```math
 (a+b)z=\sum_i(a\rho_i+b\rho_i)\otimes x_i=az+bz,
 \qquad (ab)z=\sum_i a(b\rho_i)\otimes x_i=a(bz).
```

Also $1z=z$. Additivity of the endomorphism gives $a(z+w)=az+aw$. The additive group is abelian, so these identities establish the vector space structure over $P$.
