# 9.1 — Brackets of derivations (unnumbered check)

**Label:** 9.1 (unnumbered check)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch09-s01-lie-algebras-and-tangent-spaces.tex#L6)

**Status:** Solved

For derivations $D,E$ of $A$, applying the product rule twice gives

```math
DE(fg)=DE(f)g+E(f)D(g)+D(f)E(g)+fDE(g).
```

Subtract the analogous expression with $D,E$ exchanged. The mixed terms cancel, leaving $[D,E](fg)=[D,E](f)g+f[D,E](g)$. Thus the commutator is a derivation. The commutator in the associative algebra of linear endomorphisms is alternating and satisfies Jacobi by expansion, so this gives a Lie algebra. If both derivations commute with every $\lambda_x$, so do both compositions and their difference. Consequently the left invariant derivations form a Lie subalgebra.
