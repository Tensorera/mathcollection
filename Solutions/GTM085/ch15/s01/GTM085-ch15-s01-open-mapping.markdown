# 15.1.4(d) ⇒ (e) (open mapping estimate)

**Label:** 15.1.4(d) ⇒ (e) (open mapping estimate)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L124-L135)

The measure space $\mathbf M$ is Banach in the total variation norm by its identification with $C(T)^*$. The sequence space $\ell^\infty(E)$ is Banach. The restriction map $R\mu=\widehat\mu|E$ is linear and bounded because $|\widehat\mu(n)|\leq\|\mu\|$. Statement (d) means that $R$ is onto. The open mapping theorem therefore gives $r>0$ such that the image of the open unit ball contains the ball of radius $r$ around zero. Applying this to $r\phi/(2\|\phi\|_\infty)$ and rescaling gives a preimage of norm at most $2\|\phi\|_\infty/r$ for nonzero $\phi$. Use the zero measure for zero data. This proves (15.1.2), without requiring a linear choice of preimages.

For completeness, split $\psi\in c_0(E)$ of norm at most one into the finite bands $E_k$ in the text. Each band function $\psi_k$ has a representing measure of norm at most $B'2^{-k+1}$. Choose a polynomial $t_k$ by 15.1.2 with $\widehat t_k=1$ on $E_k$ and $\|t_k\|_1\leq2$. Then $t_k*\mu_k$ has the prescribed band restriction and norm at most $2B'2^{-k+1}$. Their series converges in $L^1$ and has coefficient restriction $\psi$. Scaling and the Riemann–Lebesgue inclusion prove (e).
