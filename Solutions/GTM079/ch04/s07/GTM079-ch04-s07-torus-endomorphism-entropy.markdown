# §4.7 (4) Endomorphisms of Compact Groups

**Label:** §4.7 (4) Endomorphisms of Compact Groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L72-L74) · [Theorem 8.15](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-entropy-of-affine-transformations.tex#L336-L350)

Let $A$ be a surjective endomorphism of the $n$-torus with representing integer matrix $M$. The entropy formula announced here is the linear case of Theorem 8.15, with the translation element equal to the identity. Its hypotheses hold because the torus is compact metrizable, $A$ is surjective and the measure is normalized Haar. The result is

```math
h_m(A)=\sum_{j=1}^n\max\{0,\log|\lambda_j|\},
```

where the eigenvalues of $M$ are counted with algebraic multiplicity. Surjectivity gives nonzero determinant, so all these logarithms are defined. Eigenvalues of modulus one contribute zero, as do contracting eigenvalues after taking the positive part. Equivalently the entropy is the logarithm of the product of the moduli of the expanding eigenvalues, with the empty product equal to one.

For example $z\mapsto z^d$ with nonzero integer $d$ has entropy $\log|d|$, and a rotation-free linear map whose eigenvalues all have modulus one has zero entropy. Line 74 points to a general compact-group formula without stating it or requesting a derivation. The calculation here addresses the specified torus formula.
