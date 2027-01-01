# Chapter V, §4 — elementary Lefschetz decomposition without representation theory

**Label:** Chapter V, §4 — elementary Lefschetz decomposition without representation theory

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s04-differential-operators-on-a-kahler-manifold.tex#L344)

Work first in one fiber. Let $P^k=\ker\Lambda$ on degree $k$. Since $\Lambda=L^*$, orthogonal decomposition gives $\wedge^k=P^k\oplus L(\wedge^{k-2})$. Iterating gives a spanning sum of powers of $L$ applied to primitive vectors. The elementary identity $[\Lambda,L]|_{\wedge^k}=(n-k)I$ follows by counting occupied members of each real orthonormal pair. Its telescoping expansion gives $\Lambda L^ju=j(n-k-j+1)L^{j-1}u$ for $u\in P^k$. If $u\ne0$, apply this at the first zero power to see that its last nonzero power is $n-k$. Thus a surviving term $L^ju$ in degree $r=k+2j$ requires $j\ge\max(0,r-n)$.

In a relation among surviving terms, applying $\Lambda$ to the power of the largest index kills all terms of smaller index and leaves a nonzero scalar times the largest primitive coefficient. Descending proves uniqueness. The same elimination explicitly recovers each coefficient through smooth fiberwise operators, so the decomposition extends to smooth differential forms. Together with the normal-coordinate wedge and contraction calculation of Theorem 4.8 this gives a derivation of the Kähler identities independent of Lie representation theory.
