# GTM176 · Problem 2-14

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Volumes are integrals of $1$ with respect to the Riemannian densities $\mu_{\widetilde g},\mu_g$. Since $\pi$ is a local isometry, $\pi^\ast \mu_g=\mu_{\widetilde g}$ (Proposition 2.44).

Cover $M$ by finitely many evenly covered open sets $U_1,\dots,U_m$, and let $\lbrace \psi_j\rbrace$ be a partition of unity subordinate to this cover. $\pi^{-1}(U_j)$ is the disjoint union of $k$ open sets $\widetilde U_j^1,\dots,\widetilde U_j^k$, each mapped by $\pi$ isometrically onto $U_j$. The functions $\psi_j\circ\pi$ form a partition of unity on $\widetilde M$. So

```math
\mathop{\mathrm{Vol}}(\widetilde M)=\sum_j\int_{\widetilde M}(\psi_j\circ\pi)\,\mu_{\widetilde g}=\sum_j\sum_{i=1}^k\int_{\widetilde U_j^i}\pi^*(\psi_j\mu_g)=\sum_j\sum_{i=1}^k\int_{U_j}\psi_j\,\mu_g=k\sum_j\int_M\psi_j\,\mu_g=k\mathop{\mathrm{Vol}}(M).\qquad\blacksquare
```
