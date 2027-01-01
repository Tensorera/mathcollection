# 9.

**Label:** 9.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L61)

If $p=q$, the group is a finite $p$-group and hence nilpotent and solvable. Assume $p\ne q$.

The number $n_p$ of Sylow $p$-subgroups divides $q$, so it is one or $q$. If it is one, the normal subgroup of order $p^2$ is abelian and the quotient of order $q$ is cyclic. Theorem 7.11 gives solvability.

Otherwise $n_p=q\equiv1\pmod p$, forcing $q>p$. The number $n_q$ divides $p^2$ and is one modulo $q$. The value $p$ is impossible. If $n_q=p^2$, then $q\mid(p-1)(p+1)$. Since $q>p$, this forces $q=p+1$, so $p=2,q=3$. In that exceptional case four distinct order-three subgroups would contribute eight nonidentity elements, leaving only four elements including the identity. Every Sylow 2-subgroup would have to consist of exactly these four elements, contradicting $n_p=q$. Therefore $n_q=1$.

The normal subgroup of order $q$ is cyclic and its quotient has order $p^2$, hence is abelian. Another application of Theorem 7.11 completes the proof.
