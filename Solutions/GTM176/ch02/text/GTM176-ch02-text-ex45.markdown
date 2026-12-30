# GTM176 · Exercise 2.45

- **Statement:** [ch02-s15-the-volume-form-and-integration.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s15-the-volume-form-and-integration.tex)
- **Status:** Solved

**Uniqueness.** A density on an $n$-dimensional vector space is determined by its value on one basis (for $T$ linear, $\mu(TE_1,\dots,TE_n)=|\det T|\mu(E_1,\dots,E_n)$). By (2.18) the value on orthonormal frames is prescribed.

**Existence.** For a local orthonormal frame $(E_i)$ with coframe $(\varepsilon^i)$ on $U$ let $\mu_U=|\varepsilon^1\wedge\dots\wedge\varepsilon^n|$, that is, $\mu_U(v_1,\dots,v_n)=|\varepsilon^1\wedge\dots\wedge\varepsilon^n(v_1,\dots,v_n)|=|\det(\varepsilon^i(v_j))|$. The $n$-form $\varepsilon^1\wedge\dots\wedge\varepsilon^n$ is smooth and nowhere zero, so $\mu_U$ is a smooth positive density on $U$.

If $(\widetilde E_j)$ is another orthonormal frame on $\widetilde U$, then on $U\cap\widetilde U$: $\widetilde E_j=A_j^iE_i$ with an orthogonal matrix $A$, and $\mu_U(\widetilde E_1,\dots,\widetilde E_n)=|\det A|=1$. So $\mu_U$ satisfies (2.18) for every orthonormal frame, and by uniqueness $\mu_U=\mu_{\widetilde U}$ on $U\cap\widetilde U$. So these densities agree on overlaps and define a global smooth positive density $\mu$ satisfying (2.18). $\blacksquare$
