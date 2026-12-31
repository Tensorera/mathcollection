# 8.1 — Stabilizers and conjugacy (unnumbered check)

**Label:** 8.1 (unnumbered check)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch08-s01-group-actions.tex#L12)

**Status:** Solved

If $z=x\cdot y$, then $h\cdot z=z$ holds exactly when $(x^{-1}hx)\cdot y=y$. Hence $G_z=xG_yx^{-1}$. The orbit map also induces the asserted bijection $G/G_y\to G\cdot y$, since $a\cdot y=b\cdot y$ is equivalent to $b^{-1}a\in G_y$.

The parenthetical converse in the source is false for a general action. Let any group act trivially on a set with two distinct points $y,z$. Both stabilizers equal the whole group and thus are conjugate, yet the two singleton orbits are different. This also works for an algebraic group acting trivially on the affine line. Conjugacy of stabilizers implies that the corresponding orbits are isomorphic as abstract $G$-sets, by the coset description, which does not force equality as subsets of the given space.
