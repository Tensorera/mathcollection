# Theorem 4.16

**Label:** Theorem 4.16

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L24-L40) · [Lemma 4.15](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L10-L18)

Every measurable set can be approximated arbitrarily closely in measure by sets of $\mathcal B_0$. Indeed the class of sets admitting such approximation contains $\mathcal B_0$, is closed under complements, and is closed under countable unions by first approximating a union by a finite initial union in the finite measure space and then approximating its finitely many members. It therefore contains $\sigma(\mathcal B_0)$, and the hypothesis of equality modulo zero extends this to $\mathcal B$.

Let $C_1,\ldots,C_r$ be the atoms of $\mathcal C$. The case $r=1$ uses the trivial algebra. Otherwise choose $\delta$ from Lemma 4.15 for $r,\varepsilon$. Choose $B_i\in\mathcal B_0$ for $1\le i<r$ with $\sum_{i<r}m(B_i\triangle C_i)<\delta/2$. Define $D_i=B_i\setminus\bigcup_{j<i}B_j$ for $i<r$ and $D_r=X\setminus\bigcup_{i<r}D_i$. These are disjoint measurable cells in $\mathcal B_0$ and cover $X$.

Outside $N=\bigcup_{i<r}(B_i\triangle C_i)$ the new labels agree with the original ones. Every disagreement contributes exactly two to the sum of the indicators of cellwise symmetric differences. Hence $\sum_im(D_i\triangle C_i)\le2m(N)<\delta$. Empty cells can be retained as zero-probability labels for the entropy estimate and omitted from the generated algebra. Lemma 4.15 gives $d(\mathcal C,\mathcal D)<\varepsilon$ for $\mathcal D=\sigma(D_1,\ldots,D_r)$. This algebra is finite and contained in $\mathcal B_0$, which is closed under finite Boolean operations.

This disjointification also avoids the malformed formula for the final cell on line 28.
