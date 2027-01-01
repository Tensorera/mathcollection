# Lemma 2.30, unnumbered exercise, line 100

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s06-polarities.tex#L93-L100)

**Status:** Solved

Put $v=(x,y,z)$. Absoluteness means incidence with the polar, so the expression to set equal to zero is $vAv^{\prime\phi}$, using $\phi=1$ in the orthogonal case. Expanding by rows gives

```math
\begin{aligned}
 &a_{11}xx^\phi+a_{22}yy^\phi+a_{33}zz^\phi\\
 &+a_{12}xy^\phi+a_{21}yx^\phi+a_{13}xz^\phi+a_{31}zx^\phi\\
 &+a_{23}yz^\phi+a_{32}zy^\phi.
\end{aligned}
```

For a symmetric matrix and $\phi=1$, paired terms combine into twice the three mixed products exactly as in (1). For a Hermitian matrix the expansion shows that (2) omits $a_{23}yz^\phi$.

For example, over $GF(4)$ with squaring as $\phi$, use the invertible Hermitian matrix exchanging the second and third coordinates and fixing the first. At $(0,1,1)$ the actual expression is $1+1=0$, whereas the printed expression is $1$. Thus (2) as printed is false.
