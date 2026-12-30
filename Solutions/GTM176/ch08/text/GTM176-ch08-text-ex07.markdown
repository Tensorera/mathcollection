# GTM176 · Exercise 8.7

- **Statement:** [ch08-s01-the-second-fundamental-form.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s01-the-second-fundamental-form.tex)
- **Status:** Solved

$\nabla^\perp_XN=(\widetilde\nabla_XN)^\perp$, where $X$ and $N$ are extended to smooth vector fields on an open subset of $\widetilde M$.

*Well defined:* $\widetilde\nabla_XN$ at $p\in M$ depends only on $X_p\in T_pM$ and on the values of $N$ along a curve in $M$ with velocity $X_p$ (Proposition 4.26), hence only on $N|_ M$. Smoothness: $\widetilde\nabla_XN$ is smooth along $M$, and the normal projection is a smooth bundle homomorphism. Such extensions exist locally; so $\nabla^\perp_XN$ is a well-defined smooth section of $NM$.

*Connection:* linearity over $C^\infty(M)$ in $X$ and over $\mathbb R$ in $N$ follow from those of $\widetilde\nabla$. For $f\in C^\infty(M)$ (extended), $\nabla_X^\perp(fN)=\big(f\widetilde\nabla_XN+(Xf)N\big)^\perp=f\nabla_X^\perp N+(Xf)N$, as $N$ is normal.

*Compatibility:* $X\langle N_1,N_2\rangle=\langle\widetilde\nabla_XN_1,N_2\rangle+\langle N_1,\widetilde\nabla_XN_2\rangle=\langle\nabla_X^\perp N_1,N_2\rangle+\langle N_1,\nabla^\perp_XN_2\rangle$, because the tangential parts are orthogonal to $N_1,N_2$. $\blacksquare$
