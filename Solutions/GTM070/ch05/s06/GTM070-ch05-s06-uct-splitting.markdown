# Theorem 6.2. Splitting and naturality in the coefficient group

**Label:** Theorem 6.2. Splitting and naturality in the coefficient group

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s06-the-universal-coefficient-theorem.tex#L157-L172)

Fix a chain projection $f:K\to H(K)$ as in the text, with $f_*=1$. Since the target has zero differential, $H_n(H(K)\otimes G)=H_n(K)\otimes G$ and its comparison map $\alpha'$ is the identity. Naturality of $\alpha$ gives $r_G\alpha_G=1$, where $r_G=(f\otimes1_G)_*$ under this identification.

Thus $H_n(K\otimes G)=\operatorname{im}\alpha_G\oplus\ker r_G$. Exactness of the universal coefficient sequence identifies $\beta_G|_{\ker r_G}$ with an isomorphism onto $\operatorname{Tor}(H_{n-1}(K),G)$. Indeed its kernel is zero, and for a lift $v$ of a Tor class, $v-\alpha_Gr_Gv$ is a lift in $\ker r_G$.

For $u:G\to G'$ the chain maps $f\otimes1$ commute with $1\otimes u$, so $r_{G'}(1\otimes u)_*=(1\otimes u)r_G$ on homology. The kernel summands are therefore preserved. Naturality of $\alpha$ and $\beta$ makes the resulting direct-sum isomorphism natural in $G$. The choice of $f$ was fixed for $K$, so the argument supplies no naturality in the complex variable.
