# Chapter 2 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L190)

**Status:** Solved

A sesquilinear functional is linear in its first variable and conjugate-linear in its second. Applying these two properties to a zero relation gives the two required conditions.

Conversely every vector is a finite combination of generators. Define

```math
\psi\left(\sum_i a_i x_i,\sum_j b_j y_j\right)=\sum_{i,j}a_i\overline{b_j}\,\psi_0(x_i,y_j).
```

The difference of two representations of the first vector is a zero relation, whose contribution vanishes for each $y_j$ by the first condition. The difference of two representations of the second vector contributes zero for each $x_i$ by the conjugated condition. Thus the formula is well defined. It is sesquilinear by distribution over finite sums and agrees with the data on generators. Every extension must have this formula, proving uniqueness.

If $\psi$ is symmetric, restriction gives the stated conjugate symmetry on $G$. Conversely the functional $(x,y)\mapsto\overline{\psi(y,x)}$ is sesquilinear with the same generator values under that condition. Uniqueness makes it equal to $\psi$ everywhere.
