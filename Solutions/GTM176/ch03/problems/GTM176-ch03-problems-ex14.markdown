# GTM176 · Problem 3-14

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

For $A=\begin{pmatrix}e^z&0&x\cr 0&e^{-z}&y\cr 0&0&1\end{pmatrix}$, $A^{-1}=\begin{pmatrix}e^{-z}&0&-e^{-z}x\cr 0&e^z&-e^zy\cr 0&0&1\end{pmatrix}$ and

```math
A^{-1}dA=\begin{pmatrix}dz&0&e^{-z}dx\\0&-dz&e^zdy\\0&0&0\end{pmatrix}.
```

So $\theta^1=e^{-z}dx$, $\theta^2=e^zdy$, $\theta^3=dz$ is a left-invariant coframe, and the left-invariant metrics are exactly $g=\sum h_{\alpha\beta}\theta^\alpha\theta^\beta$ with a constant symmetric positive definite matrix:

```math
g=h_{11}e^{-2z}dx^2+h_{22}e^{2z}dy^2+h_{33}dz^2+2h_{12}\,dx\,dy+2h_{13}e^{-z}dx\,dz+2h_{23}e^z\,dy\,dz .
```

**No bi-invariant metrics.** Let $X$ be the element of the Lie algebra with the single entry $1$ at the place of $x$, and $\varphi_t=\mathop{\mathrm{diag}}(e^t,e^{-t},1)\in\mathrm{Sol}$. Then $\mathrm{Ad}(\varphi_t)X=\varphi_tX\varphi_t^{-1}=e^tX$, which is unbounded. By Theorem 3.14 there is no bi-invariant metric. $\blacksquare$
