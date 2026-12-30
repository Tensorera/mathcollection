# GTM176 · Problem 3-12

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** in (b) $n\ge2$; $\mathbb U^1\cong\mathbb R^+$ is abelian and has bi-invariant metrics

From $\begin{pmatrix}I&0\cr x^T&y\end{pmatrix}\begin{pmatrix}I&0\cr x'^T&y'\end{pmatrix}=\begin{pmatrix}I&0\cr x^T+yx'^T&yy'\end{pmatrix}$ the multiplication is $(x,y)(x',y')=(x+yx',\thinspace yy')$.

**(a)** The left translation by $(a,b)$ is $(x,y)\mapsto(a+bx,by)$. Under it $dx^i\mapsto b\thinspace dx^i$, $dy\mapsto b\thinspace dy$, $y\mapsto by$. So $\breve g_R^4=R^2\frac{|dx|^2+dy^2}{y^2}$ is preserved.

**(b)** Let $n\ge2$. The Lie algebra consists of the matrices $\begin{pmatrix}0&0\cr \xi^T&\eta\end{pmatrix}$. For $\varphi=(0,b)$, $b\gt 0$,

```math
\mathrm{Ad}(\varphi)\begin{pmatrix}0&0\\\xi^T&0\end{pmatrix}=\begin{pmatrix}I&0\\0&b\end{pmatrix}\begin{pmatrix}0&0\\\xi^T&0\end{pmatrix}\begin{pmatrix}I&0\\0&b^{-1}\end{pmatrix}=\begin{pmatrix}0&0\\b\xi^T&0\end{pmatrix}.
```

If there were a bi-invariant metric, by Proposition 3.12 its inner product would satisfy $|\xi|=|b\xi|=b|\xi|$ for all $b\gt 0$, impossible for $\xi\neq0$ (such $\xi$ exist, as $n-1\ge1$). $\blacksquare$
