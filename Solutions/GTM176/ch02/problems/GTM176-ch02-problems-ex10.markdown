# GTM176 · Problem 2-10

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

If $X=\mathop{\mathrm{grad}}f$, then $Xf=df(X)=\langle\mathop{\mathrm{grad}}f,X\rangle=|X|^2$, and $X$ is orthogonal to the level sets at regular points by Problem 2-9.

Conversely suppose $Xf\equiv|X|^2$ and $X$ is orthogonal to the level sets at regular points. As $X$ is nowhere zero, $df(X)=|X|^2\gt 0$, so every point is regular. Let $p\in M$. The tangent space of the level set through $p$ is the hyperplane $\ker df_p$, and both $X_p$ and $\mathop{\mathrm{grad}}f|_ p$ are orthogonal to it. So $X_p=\lambda\mathop{\mathrm{grad}}f|_ p$ for some $\lambda$, $\lambda\neq0$. Then $|X_p|^2=df(X_p)=\langle\mathop{\mathrm{grad}}f,X_p\rangle=\frac1\lambda|X_p|^2$, so $\lambda=1$. $\blacksquare$
