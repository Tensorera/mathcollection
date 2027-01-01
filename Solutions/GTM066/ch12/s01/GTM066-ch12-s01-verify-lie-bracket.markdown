# Section 12.1, Lie bracket verification

**Label:** Section 12.1, Lie bracket verification

**Source:** [Invariant Operators and Lie Algebras, lines 17–25](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch12-s01-invariant-operators-and-lie-algebras.tex#L17)

**Status:** Solved

Write $[D,E]=DE-ED$ for composition commutators. Left invariance is preserved by sums, differences and compositions, so the bracket of two left-invariant derivations is left-invariant. Expanding by Leibniz's rule gives

```math
DE(ab)=DE(a)b+E(a)D(b)+D(a)E(b)+aDE(b).
```

The analogous formula for $ED(ab)$ has the same two mixed terms. Subtraction proves $[D,E](ab)=[D,E](a)b+a[D,E](b)$, so the bracket is again a derivation.

**(i)** Composition is bilinear over $k$, hence so is its commutator.

**(ii)** We have $[D,D]=D^2-D^2=0$ in every characteristic.

**(iii)** For three operators $X,Y,Z$, expand $[[X,Y],Z]=XYZ-YXZ-ZXY+ZYX$. Add its two cyclic permutations. Each of the six ordered products occurs once with positive and once with negative coefficient, giving zero. This proves the Jacobi identity with no division by integers.

**Source note.** The matrix environment on line 25 obscures the brackets of the first summand. The identity verified here is $[[D_1,D_2],D_3]+[[D_2,D_3],D_1]+[[D_3,D_1],D_2]=0$.
