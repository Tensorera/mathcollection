# Theorem 2.5

**Label:** Theorem 2.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s03-conjugacy-of-measure-preserving-transformations.tex#L24-L26) · [Definition 2.4](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s02-isomorphism-of-measure-preserving-transformations.tex#L26-L42)

Let $\phi:M_1\to M_2$ be the given bimeasurable measure-preserving bijection of conull forward-invariant sets, satisfying $\phi T_1=T_2\phi$. Define $\Phi([B])=[\phi^{-1}(B\cap M_2)]$. Preservation of measure makes this independent of the representative. Relative complements in $M_i$ represent ambient complements modulo null sets, so inverse images give a Boolean sigma-homomorphism preserving measure. The corresponding map constructed from $\phi^{-1}$ is its inverse.

Write $P_i[B]=[T_i^{-1}B]$. For $x\in M_1$, forward invariance and intertwining give

```math
x\in T_1^{-1}\phi^{-1}(B\cap M_2)\iff \phi(T_1x)\in B\iff T_2(\phi x)\in B\iff x\in\phi^{-1}(T_2^{-1}B\cap M_2).
```

The two sets agree on a conull domain. Consequently $P_1\Phi=\Phi P_2$, proving conjugacy.
