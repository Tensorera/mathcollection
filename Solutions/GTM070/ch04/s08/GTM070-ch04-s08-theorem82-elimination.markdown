# Theorem 8.2. Elimination of the selected face coefficients

**Label:** Theorem 8.2. Elimination of the selected face coefficients

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch04-s08-homology-groups-of-a-pseudomanifold.tex#L62-L68)

Use the enumeration of the proof and write $F_i=e_i^{n-1}$, $E_i=e_i^n$. Process $i=k,k-1,\ldots,2$ in decreasing order. If the current coefficient of $F_i$ is $a$, replace the cycle $z$ by $z-a[E_i:F_i]dE_i$. This is a homologous cycle because $d^2=0$, and the coefficient of $F_i$ becomes $a-a[E_i:F_i]^2=0$.

For a previously eliminated $F_j$ with $j>i$, the cell $E_i$ might be its parent. Thus the naive decreasing-order procedure could reintroduce a coefficient. To avoid this, use the following subtree version of the elimination. For each $i\ge2$, let $S_i$ be the sum of the coherently tree-oriented top cells in the subtree rooted at $E_i$. A selected face shared within this subtree cancels in $dS_i$, and a selected face outside it contributes nothing. The only selected face with nonzero coefficient is $F_i$, where the coefficient is $[E_i:F_i]=\pm1$. Replace $z$ by $z-a[E_i:F_i]dS_i$ instead. This kills $F_i$ without changing any other selected coefficient. Applying this replacement once for each $i$ produces a homologous cycle with all required coefficients zero.

Equivalently one can process individual cells in increasing index order, since every selected face of $E_i$ except its parent face then corresponds to a still unprocessed child.
