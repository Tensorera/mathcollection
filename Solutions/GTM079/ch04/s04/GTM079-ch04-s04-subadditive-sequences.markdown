# Theorem 4.9

**Label:** Theorem 4.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L46-L72)

Let $L=\inf_{k\ge1}a_k/k$, allowing $L=-\infty$, and set $a_0=0$ for bookkeeping. Fix $k\ge1$ and write $n=qk+r$ with $0\le r<k$. Iterated subadditivity yields $a_n\le qa_k+a_r$. Since there are finitely many possible remainders, $a_r/n\to0$ uniformly over them, and $q/n\to1/k$. Hence $\limsup_{n\to\infty}a_n/n\le a_k/k$.

This is true for each $k$, so the upper limit is at most $L$. The definition of the infimum gives $a_n/n\ge L$ for all $n$. If $L$ is finite, the lower and upper limits therefore equal $L$. If $L=-\infty$, the upper limit is bounded above by arbitrarily negative real numbers, which precisely means convergence to $-\infty$. This establishes the theorem in both cases.
