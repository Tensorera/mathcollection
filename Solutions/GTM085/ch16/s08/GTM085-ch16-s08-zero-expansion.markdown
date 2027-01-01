# 16.8.3(b)

**Label:** 16.8.3(b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s08-direct-sum-decompositions-and-idempotent-multipliers.tex#L81)

It suffices to subtract two expansions and prove uniqueness of the zero expansion. Suppose $\sum_{i\in I_r}f_i\to0$ in $E$. Fix $j$. If $S_j$ is empty then $f_j=0$. Otherwise for $n\in S_j$, all the other components have zero $n$th coefficient. Since eventually $j\in I_r$, the coefficient of each sufficiently late sum equals $\widehat f_j(n)$. Its limit is zero. Hence $\widehat f_j$ vanishes on $S_j$ and it already vanishes on the complement by membership in $V_j$. Fourier uniqueness gives $f_j=0$. This holds for all $j$.

The conclusion at line 91 should read $\widehat f_j(n)=0$. The argument concerns the Fourier coefficient, whereas $f_j(n)$ without the hat denotes a function value.
