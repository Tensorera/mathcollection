# GTM176 · Problem 2-18

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** *Uniqueness.* The pairing $\Lambda^kT_p^\ast M\times\Lambda^{n-k}T_p^\ast M\to\Lambda^nT_p^\ast M\cong\mathbb R$, $(\omega,\zeta)\mapsto\omega\wedge\zeta$, is nondegenerate: for a basis $(\varepsilon^i)$, $\varepsilon^I\wedge\varepsilon^J$ ($I,J$ increasing) is $\pm\varepsilon^1\wedge\dots\wedge\varepsilon^n$ if $J$ is the complement of $I$ and $0$ otherwise. So if $\omega\wedge\zeta=\omega\wedge\zeta'$ for all $\omega$, then $\zeta=\zeta'$. So $\ast \eta$ is determined by the condition at each point.

*Existence.* Let $(\varepsilon^i)$ be an oriented orthonormal coframe on $U$. For an increasing multi-index $I$ let $J$ be the complementary increasing multi-index and $s(I)=\pm1$ the sign of the permutation $(I,J)$ of $(1,\dots,n)$, so that $\varepsilon^I\wedge\varepsilon^J=s(I)\thinspace dV_g$. Define $\ast \varepsilon^I=s(I)\varepsilon^J$ and extend linearly over functions. Then $\varepsilon^{I'}\wedge\ast \varepsilon^I=\delta_{II'}dV_g=\langle\varepsilon^{I'},\varepsilon^I\rangle dV_g$, and by bilinearity the condition holds for all $\omega,\eta$. This is a smooth bundle homomorphism over $U$, and by uniqueness the local definitions agree on overlaps. (For $k=0$, $\ast 1=dV_g$; for $k=n$, $\ast dV_g=1$.)

**(b)** For $\omega\in\Lambda^0$ (a function) the condition is $\omega\thinspace {\ast f}=\omega f\thinspace dV_g$, so $\ast f=f\thinspace dV_g$.

**(c)** It is enough to take $\omega=\varepsilon^I$. $\ast \varepsilon^I=s(I)\varepsilon^J$, $\ast \varepsilon^J=s(J)\varepsilon^I$, where $\varepsilon^J\wedge\varepsilon^I=s(J)dV_g$. As $\varepsilon^J\wedge\varepsilon^I=(-1)^{k(n-k)}\varepsilon^I\wedge\varepsilon^J$, $s(J)=(-1)^{k(n-k)}s(I)$. So $\ast \ast \varepsilon^I=s(I)s(J)\varepsilon^I=(-1)^{k(n-k)}\varepsilon^I$. $\blacksquare$
