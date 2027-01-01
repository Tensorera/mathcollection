# Theorem 1.2, properties (2) and (3)

**Label:** Theorem 1.2, properties (2) and (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch03-s01-the-algebra-of-power-series.tex#L74)

**Status:** Solved

Write $f=\sum a_\nu z^\nu$, $g=\sum b_\nu z^\nu$. The norm is $\sum_\nu |a_\nu|t^\nu$. Absolute homogeneity follows by factoring out the scalar modulus. The triangle inequality follows termwise from $|a_\nu+b_\nu|\le |a_\nu|+|b_\nu|$. Every weight is positive, so zero norm forces every coefficient to vanish.

For the Cauchy product, nonnegative summation gives

```math
\|f\circ g\|_t\le\sum_\lambda\sum_{\nu+\mu=\lambda}|a_\nu||b_\mu|t^{\nu+\mu}=\|f\|_t\|g\|_t.
```

Finiteness of these bounds proves closure as well. The coefficient map $f\mapsto(a_\nu t^\nu)_\nu$ identifies the space isometrically with $\ell^1(\mathbb N_0^n)$, since an inverse image converges absolutely on the polydisc of radii $t$. This also gives completeness.
