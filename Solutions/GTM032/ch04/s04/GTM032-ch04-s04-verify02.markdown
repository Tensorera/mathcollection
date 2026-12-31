# Chapter IV, §4 — Fractional linear transformation homomorphism

**Label:** Chapter IV, §4, verification of the fractional linear transformation homomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex05-exercises.tex#L80) · [Formula (2)](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex05-exercises.tex#L62)

**Status:** Solved

For $M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\operatorname{GL}_2(\Phi)$ put $f_M(X)=(aX+b)/(cX+d)$. This is nonconstant, and solving $Y=f_M(X)$ gives $X=(dY-b)/(-cY+a)=f_{M^{-1}}(Y)$. Thus $f_M(\xi)$ is transcendental and generates $\Phi(\xi)$, giving a $\Phi$-automorphism $s_M$ by substitution.

For $N=\begin{pmatrix}e&f\\g&h\end{pmatrix}$ direct substitution gives

```math
f_M(f_N(X))=\frac{(ae+bg)X+(af+bh)}{(ce+dg)X+(cf+dh)}=f_{MN}(X).
```

In the book's right-action notation $\xi^{s_Ms_N}=(f_M(\xi))^{s_N}=f_M(f_N(\xi))$, so $s_Ms_N=s_{MN}$. The identity matrix gives the identity automorphism. Finally $f_M(\xi)=\xi$ forces $c\xi^2+(d-a)\xi-b=0$, hence $c=b=0$ and $a=d\ne0$ by transcendence. Thus the kernel consists exactly of the nonzero scalar matrices.
