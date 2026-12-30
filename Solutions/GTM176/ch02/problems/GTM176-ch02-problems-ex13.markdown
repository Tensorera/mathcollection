# GTM176 · Problem 2-13

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $\dim\widetilde M=n+1$, $\dim M=n$.

**Suppose $N$ is a global unit normal field.** Let $\omega=(N\lrcorner dV_{\widetilde g})|_ M$, a smooth $n$-form on $M$: $\omega(X_1,\dots,X_n)=dV_{\widetilde g}(N,X_1,\dots,X_n)$. For an orthonormal basis $(E_1,\dots,E_n)$ of $T_pM$, $(N_p,E_1,\dots,E_n)$ is an orthonormal basis of $T_p\widetilde M$, so $\omega(E_1,\dots,E_n)=\pm1\neq0$. So $\omega$ is nowhere vanishing and $M$ is orientable. Give $M$ the orientation determined by $\omega$, i.e. $(E_i)$ is oriented if $(N,E_1,\dots,E_n)$ is an oriented basis of $T\widetilde M$. Then $\omega(E_1,\dots,E_n)=1$ for every oriented orthonormal frame, so $\omega=dV_g$.

**Suppose $M$ is orientable,** and choose an orientation. For $p\in M$ there are exactly two unit normal vectors; let $N_p$ be the one such that $(N_p,E_1,\dots,E_n)$ is an oriented basis of $T_p\widetilde M$ for an oriented orthonormal basis $(E_i)$ of $T_pM$. This does not depend on the choice of $(E_i)$. *Smoothness:* near $p$ take an adapted orthonormal frame $(\widetilde E_1,\dots,\widetilde E_{n+1})$ of $\widetilde M$ (Proposition 2.14) on a neighborhood with $M\cap\widetilde U$ connected. $\widetilde E_{n+1}|_ M$ is a smooth unit normal field, and $N=\pm\widetilde E_{n+1}$ with a sign that is locally constant, because orientations are continuous. So $N$ is smooth. With this choice of $N$ and of the orientation of $M$, formula (2.17) holds by the first part. $\blacksquare$
