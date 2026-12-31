# Proof discussion after Appendix Theorem 3.5 — Sobolev bounds for a minimizing sequence

**Label:** Proof discussion after Appendix Theorem 3.5 — Sobolev bounds for a minimizing sequence

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/back01-s03-hitchin-equations.tex#L67)

Let $D_j''\Phi_j=0$ and assume the two bounds stated in the source, namely bounded $\|\Phi_j\|_2$ and bounded $\|R_{D_j}+[\Phi_j,\Phi_j^*]\|_2$. Put $B_j=[\Phi_j,\Phi_j^*]$. The integrated Bochner identity for the holomorphic section of $\operatorname{End}E\otimes K$ gives, in a unitary coframe, $\|\nabla_{D_j}'\Phi_j\|_2^2=\int_X\langle i\Lambda R_{D_j},i\Lambda B_j\rangle+\int_X\langle i\Lambda R_K\Phi_j,\Phi_j\rangle$, with the contraction norm convention on two-forms. The first term follows from $\operatorname{tr}([H,A]A^*)=\operatorname{tr}(H[A,A^*])$. Since $R_K$ is fixed and bounded, substituting $R_{D_j}=(R_{D_j}+B_j)-B_j$ and applying Cauchy–Schwarz gives $\|\nabla_{D_j}'\Phi_j\|_2^2+\|B_j\|_2^2\le C\|B_j\|_2+C'\|\Phi_j\|_2^2$. Hence both terms on the left and $\|R_{D_j}\|_2$ are uniformly bounded.

After Uhlenbeck gauge fixing, write $D_j=D_0+a_j$ with $a_j$ bounded in $W^{1,2}$. The fixed-background derivative of $\Phi_j$ differs from its covariant derivative by $[a_j,\Phi_j]$. By the surface Sobolev inequality applied to $|\Phi_j|$ and the Kato inequality, the covariant derivative and $L^2$ bounds give a uniform $L^4$ bound for $\Phi_j$. Hölder's inequality and $W^{1,2}\hookrightarrow L^4$ now bound $[a_j,\Phi_j]$ in $L^2$. This proves the indicated $W^{1,2}$ bound for the fields. Weak subsequence convergence and strong $L^p$ convergence for finite $p$ follow by compact embedding. These estimates alone do not prove that the limit belongs to the original complex orbit; that is the further existence argument cited in the source.
