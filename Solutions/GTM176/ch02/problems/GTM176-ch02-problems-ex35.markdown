# GTM176 · Problem 2-35

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $\mathop{\mathrm{grad}}f$ be defined by $\widetilde g(\mathop{\mathrm{grad}}f,X)=df(X)$. In both cases $\mathop{\mathrm{grad}}f\neq0$ on $M$, since $\widetilde g(\mathop{\mathrm{grad}}f,\mathop{\mathrm{grad}}f)\ne0$. So $df\neq0$ along $M=f^{-1}(c)$, and $M$ is a regular level set, an embedded hypersurface with $T_pM=\ker df_p$. For $v\in T_pM$, $\widetilde g(\mathop{\mathrm{grad}}f,v)=df(v)=0$. So $\mathop{\mathrm{grad}}f$ is normal to $M$. By Lemma 2.59 the space $N_pM=(T_pM)^\perp$ has dimension $1$, so every nonzero normal vector at $p$ is $\nu=\lambda\mathop{\mathrm{grad}}f|_ p$ with $\lambda\neq0$, and $\widetilde g(\nu,\nu)=\lambda^2\widetilde g(\mathop{\mathrm{grad}}f,\mathop{\mathrm{grad}}f)$ has the same sign as $\widetilde g(\mathop{\mathrm{grad}}f,\mathop{\mathrm{grad}}f)$.

Now Proposition 2.70 applies: if $\widetilde g(\mathop{\mathrm{grad}}f,\mathop{\mathrm{grad}}f)\gt 0$ on $M$, $M$ is a pseudo-Riemannian submanifold of signature $(r-1,s)$; if it is negative, of signature $(r,s-1)$. $\blacksquare$
