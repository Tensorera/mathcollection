# GTM176 · Problem 3-10

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

**(a)** $\langle X,X\rangle=\langle Y,Y\rangle=1$, $\langle Z,Z\rangle=a^{-2}$, and $X,Y,Z$ are orthogonal for $g_a$.

Let $\langle A,B\rangle_1=-\frac12\mathop{\mathrm{tr}}(AB)$ on $\mathfrak{su}(2)$. It is $\mathrm{Ad}$-invariant ($\mathop{\mathrm{tr}}(\varphi A\varphi^{-1}\varphi B\varphi^{-1})=\mathop{\mathrm{tr}}(AB)$). $X^2=Y^2=Z^2=-I$ gives $\langle X,X\rangle_1=\langle Y,Y\rangle_1=\langle Z,Z\rangle_1=1$, and $XY=Z$, $YZ=X$, $ZX=Y$ have trace $0$. So $X,Y,Z$ are orthonormal for $\langle,\rangle_1$, and this is the inner product of $g_1$. By Proposition 3.12, $g_1$ is bi-invariant.

Conversely, let $g_a$ be bi-invariant. Consider $\varphi=\exp(\frac\pi4Y)=\frac1{\sqrt2}(I+Y)\in SU(2)$, $\varphi^{-1}=\frac1{\sqrt2}(I-Y)$. With $YZ=X=-ZY$, $YX=-Z=-XY$:

```math
\mathrm{Ad}(\varphi)Z=\tfrac12(I+Y)Z(I-Y)=\tfrac12(Z+YZ-ZY-YZY)=\tfrac12(Z+X+X-XY)=\tfrac12(2X)=X,
```

as $YZY=XY=Z$. By invariance $|Z|=|X|$, i.e. $a^{-1}=1$, $a=1$.

**(b)** Let $F(w,z)=\begin{pmatrix}w&z\cr -\bar z&\bar w\end{pmatrix}$, extended to a real-linear map from $\mathbb C^2$ onto the space $Q$ of matrices of this form. On $Q$ let $\langle A,B\rangle=\frac12\mathop{\mathrm{tr}}(A^\ast B)$ (real on $Q$). $|F(w,z)|^2=\frac12(2|w|^2+2|z|^2)=|w|^2+|z|^2$. So $F$ is a linear isometry from $\mathbb C^2=\mathbb R^4$ to $Q$, and it takes $\mathbb S^3$ isometrically onto $SU(2)$ with the metric induced from $Q$. This metric is left-invariant, since $\mathop{\mathrm{tr}}((\varphi A)^\ast \varphi B)=\mathop{\mathrm{tr}}(A^\ast B)$ for $\varphi\in SU(2)$. At the identity, for $A,B\in\mathfrak{su}(2)$, $A^\ast =-A$ and $\langle A,B\rangle=-\frac12\mathop{\mathrm{tr}}(AB)$, the inner product of $g_1$. So the induced metric is $g_1$, and $F:(\mathbb S^3,\mathring g)\to(SU(2),g_1)$ is an isometry. $\blacksquare$
