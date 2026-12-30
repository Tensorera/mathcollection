# GTM176 · Problem 2-16

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**Uniqueness.** Every $k$-covector is a linear combination of products $\omega^1\wedge\dots\wedge\omega^k$ of covectors, so an inner product on $\Lambda^kT_p^\ast M$ is determined by (2.26).

**Existence.** Let $(\varepsilon^i)$ be a local orthonormal coframe. Define a fiber metric over its domain by declaring $\varepsilon^I=\varepsilon^{i_1}\wedge\dots\wedge\varepsilon^{i_k}$, $i_1\lt \dots\lt i_k$, to be an orthonormal frame of $\Lambda^kT^\ast M$. It is smooth.

*It satisfies (2.26).* Both sides of (2.26) are multilinear and alternating in $(\omega^1,\dots,\omega^k)$, and in $(\eta^1,\dots,\eta^k)$. So it is enough to check it for $\omega^a=\varepsilon^{i_a}$, $\eta^b=\varepsilon^{j_b}$ with $i_1\lt \dots\lt i_k$, $j_1\lt \dots\lt j_k$. The right side is $\det(\delta^{i_aj_b})$. If $I=J$, it is $1$. If $I\neq J$, some $i_a$ is not in $J$, the $a$-th row is zero, and the determinant is $0$. So it is equal to $\langle\varepsilon^I,\varepsilon^J\rangle$.

By uniqueness the inner products obtained from different coframes agree on overlaps, so they define a global smooth fiber metric. $\blacksquare$
