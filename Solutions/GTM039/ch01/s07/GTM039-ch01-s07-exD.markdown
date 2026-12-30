# GTM039 · 1.7.D

- **Statement:** [ch01-s07-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s07-ex01-exercises.tex)
- **Status:** Solved
- **Statement issue:** H must be infinite-dimensional; on a finite-dimensional H every pure state is some ω_ξ

Let $\mathcal H$ be infinite-dimensional. Then $\mathcal C(\mathcal H)$ is a proper ideal of $\mathcal L(\mathcal H)$, and $B=\mathcal L(\mathcal H)/\mathcal C(\mathcal H)$ is a nonzero $C^\ast$-algebra with unit. By Theorem 1.7.2 $B$ has a pure state $g$. Let $\phi$ be the quotient map and $\rho=g\circ\phi$, a state of $\mathcal L(\mathcal H)$.

*$\rho$ is pure.* Let $\pi$ be the GNS representation of $B$ for $g$, with unit cyclic vector $\zeta$; it is irreducible. $\pi\circ\phi$ is a representation of $\mathcal L(\mathcal H)$ with the same image, so it is irreducible, $\zeta$ is cyclic, and $(\pi(\phi(T))\zeta,\zeta)=\rho(T)$. By 1.6.6, $\rho$ is pure.

*$\rho$ is not of the form $\omega_\xi$.* $\rho$ vanishes on all compact operators, but if $E$ is the projection on $\mathbb C\xi$, then $\omega_\xi(E)=1$.

(If $\dim\mathcal H\lt \infty$, then $\mathcal L(\mathcal H)=\mathcal C(\mathcal H)$ has only the identity representation as irreducible representation, up to equivalence, and as in Exercise 1.6.C(b) every pure state is an $\omega_\xi$. So the assumption on the dimension is needed.) $\blacksquare$
