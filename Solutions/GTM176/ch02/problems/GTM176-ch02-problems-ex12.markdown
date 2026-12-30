# GTM176 · Problem 2-12

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**Equivalence at a point.** *(a) $\Leftrightarrow$ (b):* If $(\varepsilon^i)$ is the coframe dual to $(E_i)$, one is oriented and orthonormal if and only if the other is, and $\varepsilon^1\wedge\dots\wedge\varepsilon^n(E_1,\dots,E_n)=1$. An $n$-form is determined by its value on one basis, so the statements $\omega=\varepsilon^1\wedge\dots\wedge\varepsilon^n$ and $\omega(E_1,\dots,E_n)=1$ are equivalent.

*(b) $\Leftrightarrow$ (c):* Let $(x^i)$ be oriented coordinates and $(E_i)$ an oriented orthonormal frame. Write $\partial_i=A_i^jE_j$. Then $g_{ij}=\langle\partial_i,\partial_j\rangle=\sum_kA_i^kA_j^k$, so $\det(g_{ij})=(\det A)^2$, and $\det A\gt 0$ since both frames are oriented. So $\det A=\sqrt{\det g}$. For an $n$-form $\omega$, $\omega(\partial_1,\dots,\partial_n)=\det A\cdot\omega(E_1,\dots,E_n)$. So $\omega(E_1,\dots,E_n)=1$ if and only if $\omega=\sqrt{\det g}\thinspace dx^1\wedge\dots\wedge dx^n$. (At a point of a boundary chart where no oriented chart is available for $n=1$, one uses (a) and (b) only.)

**Uniqueness** is clear from (b), since oriented orthonormal frames exist near each point.

**Existence.** For an oriented orthonormal frame $(E_i)$ on $U$ put $\omega_U=\varepsilon^1\wedge\dots\wedge\varepsilon^n$. If $(\widetilde E_i)$ is another one, $\widetilde E_i=A_i^jE_j$ with $A\in SO(n)$, then $\omega_U(\widetilde E_1,\dots,\widetilde E_n)=\det A=1$, so $\omega_U=\omega_{\widetilde U}$ on the intersection. So the forms $\omega_U$ define a global smooth form $dV_g$ satisfying (b) for every oriented orthonormal frame, hence also (a) and (c). $\blacksquare$
