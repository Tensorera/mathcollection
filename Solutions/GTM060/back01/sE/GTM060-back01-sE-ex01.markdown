# GTM060 · App. 1 E, 1

- **Statement:** [back01-ss05-e-the-curvature-tensor.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss05-e-the-curvature-tensor.tex)
- **Status:** Solved

Let $J=\begin{pmatrix}0&1\cr -1&0\end{pmatrix}$, $J^2=-E$. For $\Phi=\varphi J$

```math
e^\Phi=\sum_{m}\frac{\varphi^mJ^m}{m!}=\Big(1-\frac{\varphi^2}{2!}+\dots\Big)E+\Big(\varphi-\frac{\varphi^3}{3!}+\dots\Big)J=\cos\varphi\,E+\sin\varphi\,J=\begin{pmatrix}\cos\varphi&\sin\varphi\\-\sin\varphi&\cos\varphi\end{pmatrix}=A .
```

So $\Phi=\begin{pmatrix}0&\varphi\cr -\varphi&0\end{pmatrix}$. It is the only small skew-symmetric matrix with $e^\Phi=A$, because every skew-symmetric $2\times2$ matrix is $\varphi'J$, and $e^{\varphi'J}=A$ gives $\varphi'\equiv\varphi\pmod{2\pi}$. $\blacksquare$
