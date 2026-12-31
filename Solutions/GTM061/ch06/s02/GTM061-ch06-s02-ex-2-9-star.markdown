# Chapter VI, §2, (2.9*) Additivity

**Label:** Chapter VI, §2, (2.9*) Additivity

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s02-homology-with-local-coefficients.tex#L290)

**Status:** Solved

The printed assertion omits an essential condition. Unlike (2.9), it says only that the pieces are mutually disjoint subspaces. Take $X=[0,1]$, $A=\varnothing$, constant integer coefficients, and partition $X$ into individual points. Restriction in degree zero is the diagonal $\mathbb Z\to\prod_{x\in I}\mathbb Z$, which is not onto. Thus the unrestricted statement is false.

The conclusion holds if the pieces are disjoint open sets, or more generally if every path component is contained in one piece. Each singular simplex then lies in one piece by path connectivity of its parameter simplex. Its coefficient group and all edge transports are computed in that piece. A cochain has no finite-support requirement, so restriction is an isomorphism

```math
C^*(X,A;G)\cong\prod_\alpha C^*(X_\alpha,A_\alpha;G_\alpha).
```

The differential is componentwise. Its kernel is the product of the kernels and its image the product of the images, since preimages can be chosen independently. Taking the quotient gives the required product of cohomology groups, with the stated restriction maps.
