# Lemma 4.2 — the local ring modulo the square of the maximal ideal

**Label:** Lemma 4.2 — the local ring modulo the square of the maximal ideal

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s04-kodaira-s-embedding-theorem.tex#L34)

Define $\psi(f)=(f(p),df_p)$. Each product of two functions vanishing at $p$ has zero value and differential there by the product rule, so $m_p^2\subset\ker\psi$. Conversely take holomorphic coordinates centered at $p$. If the value and differential vanish, the convergent Taylor series starts in degree two. Grouping its monomials by two selected coordinate factors gives $f=\sum_{i,j}z_iz_jf_{ij}$ with holomorphic $f_{ij}$ on a smaller polydisc. Hence $f\in m_p^2$, proving equality of the kernel.

For any scalar $a$ and covector $\lambda=\sum b_jdz_j|_p$, the germ $a+\sum b_jz_j$ maps to $(a,\lambda)$. Thus $\psi$ is surjective and factors uniquely through an isomorphism $\mathcal O_p/m_p^2\cong\mathbf C\oplus T_p^*X$. The formula is intrinsic because the differential is coordinate independent. As an algebra the right side has product $(a,u)(b,v)=(ab,av+bu)$, so the covector summand is a square-zero ideal.
