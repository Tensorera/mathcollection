# §1.4 Remarks 1

**Label:** §1.4 Remarks 1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s05-remarks.tex#L4) · [Theorem 1.4](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s04-recurrence.tex#L8-L12)

Let $T$ be measurable and incompressible on a probability space. Define $E_N=\bigcup_{n\ge N}T^{-n}E$ for $N\ge0$. Since $T^{-1}E_N=E_{N+1}\subseteq E_N$, incompressibility gives equal measures for all these sets. Continuity from above yields $m(\bigcap_NE_N)=m(E_0)$. Since $E\subseteq E_0$, the set $F=E\cap\bigcap_NE_N$ has measure $m(E)$.

Every $x\in F$ visits $E$ at arbitrarily large positive times. If those times are $n_i$ in increasing order, then $T^{n_i}x$ visits $E$ at all the positive times $n_j-n_i$ with $j>i$, hence belongs to $F$. This gives the stronger return assertion of Theorem 1.4.

**Source defect.** Line 10 of the theorem file uses a finite upper index $r$ and a lower index independent of $N$. Those sets cannot give the asserted decreasing tails. The infinite-tail definition above also makes $E\subseteq E_0$ valid.
