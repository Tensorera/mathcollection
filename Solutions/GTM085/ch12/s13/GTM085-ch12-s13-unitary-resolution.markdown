# 12.13.6

**Label:** 12.13.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s13-the-dual-form-of-bochner-s-theorem.tex#L90-L92) · [Bochner theorem](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s13-the-dual-form-of-bochner-s-theorem.tex#L35-L37)

Take the inner product linear in its first variable. For integers $n_j$ and scalars $c_j$, unitarity gives

```math
\sum_{j,k}c_j\overline{c_k}\phi_h(n_j-n_k)=\left\|\sum_jc_jU^{n_j}h\right\|^2\geq0.
```

Bochner supplies a unique positive measure $\mu_h$ on $T$ with $\int e^{-int}\,d\mu_h(t)=(U^nh,h)$ and total mass $\|h\|^2$. Push this measure forward under $t\mapsto z=e^{-it}$ to a measure $\nu_h$ on the unit circle. Then for every Laurent polynomial $p$, $(p(U)h,h)=\int p(z)\,d\nu_h(z)$. Since $U^*=U^{-1}$, applying this to $|p|^2$ gives $\|p(U)h\|^2=\int|p|^2\,d\nu_h\leq\|p\|_\infty^2\|h\|^2$.

Uniform density of Laurent polynomials therefore extends $p\mapsto p(U)$ to a unital contractive star homomorphism on $C(\mathbb T)$. The moment formula extends by uniform limits. Polarizing the measures gives complex measures $\nu_{h,k}$ with $\int g\,d\nu_{h,k}=(g(U)h,k)$ for continuous $g$. Their sesquilinearity follows from uniqueness of representing measures. For each Borel set $E$, positivity of $\nu_h(E)$ and the bound $\nu_h(E)\leq\|h\|^2$ give $|\nu_{h,k}(E)|^2\leq\nu_h(E)\nu_k(E)$ by the Cauchy–Schwarz inequality for positive forms. Thus there is a positive contraction $P(E)$ with $(P(E)h,k)=\nu_{h,k}(E)$.

To verify the projection law, for continuous $g$ and $f$ use $(f(U)g(U)h,k)=\int fg\,d\nu_{h,k}$. Uniqueness gives $\nu_{g(U)h,k}=g\nu_{h,k}$. It also gives $\nu_{h,g(U)^*k}=g\nu_{h,k}$. Consequently $(g(U)P(E)h,k)=\int_E g\,d\nu_{h,k}$, and uniqueness once more yields $\nu_{P(E)h,k}=1_E\nu_{h,k}$. Evaluating on $F$ proves $P(F)P(E)=P(F\cap E)$. Hence these positive operators are orthogonal projections, with $P(\mathbb T)=I$. Scalar countable additivity gives weak countable additivity, and for disjoint sets orthogonality and $\sum_j\|P(E_j)h\|^2=\nu_h(\bigcup_j E_j)$ give strong countable additivity.

We obtain the spectral resolution $U=\int z\,dP(z)$ by the first moment. For bounded Borel $g$, define $g(U)=\int g\,dP$ first on simple functions and then by uniform approximation. The projection law gives multiplication and adjoints, and $\|g(U)h\|^2=\int|g|^2\,d\nu_h$. This is the bounded Borel operational calculus, extending the continuous one. With the opposite inner-product convention the corresponding parameterization is conjugated.
