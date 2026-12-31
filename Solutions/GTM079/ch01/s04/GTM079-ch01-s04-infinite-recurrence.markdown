# §1.4 Remarks 2

**Label:** §1.4 Remarks 2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s05-remarks.tex#L6) · [Recurrence statement](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s04-recurrence.tex#L8-L12)

Counting measure on $\mathbb Z$ is invariant under every bijection, including $T(x)=x+1$. For $E=\{0\}$ we have $T^n0=n\notin E$ for every positive $n$, although $m(E)=1$. Thus recurrence fails.

With $E_N=\bigcup_{n\ge N}T^{-n}E$ the tails are $\{j\in\mathbb Z:j\le-N\}$. Each has infinite counting measure and their intersection is empty. Continuity from above cannot be applied because the first set has infinite measure. This identifies the exact loss in the finite-measure proof.
