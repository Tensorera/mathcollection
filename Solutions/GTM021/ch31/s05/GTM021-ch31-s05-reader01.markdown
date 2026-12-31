# §31.5 Minimal dominant weights

**Label:** 31.5 (unnumbered minimal-weight determination)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch31-s05-multiplicities-and-minimal-highest-weights.tex#L6)

**Status:** Solved

Write $P$ for the weight lattice and $Q$ for the root lattice. Besides zero, the minimal dominant weights are the minuscule fundamental weights. In the usual Bourbaki numbering the complete list is

| Type | Nonzero minimal weights |
|---|---|
| $A_\ell$ | $\omega_1,\ldots,\omega_\ell$ |
| $B_\ell$ | $\omega_\ell$ |
| $C_\ell$ | $\omega_1$ |
| $D_\ell$ | $\omega_1,\omega_{\ell-1},\omega_\ell$ |
| $E_6$ | $\omega_1,\omega_6$ |
| $E_7$ | $\omega_7$ |
| $E_8,F_4,G_2$ | none |

Here is a criterion and a way to verify the list. If $\lambda$ is dominant and $\langle\lambda,\beta^\vee\rangle=m\ge2$ for a positive root $\beta$, then $\lambda-\beta$ lies on the segment from $\lambda$ to $s_\beta\lambda$, strictly inside it. Its dominant Weyl conjugate $\mu$ is in the convex hull of $W\lambda$, has smaller norm than $\lambda$, and differs from $\lambda$ by a root-lattice element. Every $w\lambda$ is below $\lambda$ in the real positive-root cone, by a reduced expression for $w$. Consequently $\lambda-\mu$ belongs to that cone and to $Q$, so $\mu<\lambda$. A minimal weight must therefore pair at most one with every positive coroot.

Writing $\lambda=\sum m_i\omega_i$, this condition is equivalent to $\sum m_i c_i\le1$, where $\sum c_i\alpha_i^\vee$ is the highest root of the dual root system. The coefficients equal to one give precisely the displayed nodes. For the classical types this follows from the coordinate roots $e_i-e_j$, $\pm e_i\pm e_j$, $\pm e_i$, and $\pm2e_i$ as appropriate. In the exceptional simply laced systems the highest-root coefficient lists are $(1,2,2,3,2,1)$, $(2,2,3,4,3,2,1)$, and $(2,3,4,6,5,4,3,2)$. The dual systems of $F_4,G_2$ have no coefficient one.

For sufficiency, the candidates including zero represent different classes in $P/Q$. In type $A$ their classes are $0,1,\ldots,\ell$ in $\mathbb Z/(\ell+1)$. For $B,C$ the candidate is the nontrivial class. In $D$ the vector and two half-spin weights represent the three nonzero classes. In $E_6$ the two end weights are opposite nonzero classes of order three, and in $E_7$ the listed weight is the nonzero class of order two, as follows by solving the Cartan equations for their simple-root coordinates. Every dominant weight can be decreased to a minimal one by the preceding norm-decreasing procedure, which terminates by discreteness of $P$. Any strictly smaller dominant weight below a candidate would thus yield a distinct minimal candidate in its own class, an impossibility. This proves the list. For a given group retain only the weights belonging to $X(T)$.
