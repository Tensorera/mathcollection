# Chapter 15 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L18)

**Status:** Solved

Weak convergence implies convergence of every coordinate by continuity of evaluations and norm boundedness by Proposition 15.7. Conversely suppose $x_n\to x\in c_0$ coordinatewise and $\|x_n\|_\infty\leq M$. Then $\|x\|_\infty\leq M$. Every functional on $c_0$ is represented by $a\in\ell_1$ by Problem 14B. The finite initial part of $\sum_j a_j(x_n(j)-x(j))$ tends to zero, while the tail beyond $m$ has modulus at most $2M\sum_{j>m}|a_j|$, uniformly in $n$. Taking $m$ large proves weak convergence.

The analogous statement fails in $c$. Let $x_n(j)=0$ for $j<n$ and $x_n(j)=1$ for $j\geq n$. These sequences are uniformly bounded and tend coordinatewise to zero, but the continuous functional $x\mapsto\lim_jx(j)$ takes the value one on every $x_n$. By the description of $c^*$ in Problem 14B, the additional condition $\lim_jx_n(j)\to\lim_jx(j)$ together with the two stated conditions is necessary and sufficient.
