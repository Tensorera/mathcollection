# GTM176 · Problem 7-14

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

$Rm(W,X,Y,Z)=\langle\nabla_W\nabla_XY-\nabla_X\nabla_WY-\nabla_{[W,X]}Y,Z\rangle$. Both sides are tensorial, so let $W,X,Y,Z$ be vector fields on $M$. By Problem 5-6

```math
\widetilde\nabla_{\widetilde X}\widetilde Y=\widetilde{\nabla_XY}+\tfrac12[\widetilde X,\widetilde Y]^V,\qquad[\widetilde W,\widetilde X]=\widetilde{[W,X]}+[\widetilde W,\widetilde X]^V .
```

**First term.** $\langle\widetilde\nabla_{\widetilde W}\widetilde{\nabla_XY},\widetilde Z\rangle=\langle\nabla_W\nabla_XY,Z\rangle\circ\pi$. For a vertical field $U$, $\langle U,\widetilde Z\rangle=0$, so $\langle\widetilde\nabla_{\widetilde W}U,\widetilde Z\rangle=-\langle U,\widetilde\nabla_{\widetilde W}\widetilde Z\rangle=-\frac12\langle U,[\widetilde W,\widetilde Z]^V\rangle$. With $U=\frac12[\widetilde X,\widetilde Y]^V$:

```math
\langle\widetilde\nabla_{\widetilde W}\widetilde\nabla_{\widetilde X}\widetilde Y,\widetilde Z\rangle=\langle\nabla_W\nabla_XY,Z\rangle\circ\pi-\tfrac14\langle[\widetilde X,\widetilde Y]^V,[\widetilde W,\widetilde Z]^V\rangle .
```

**Second term:** the same with $W,X$ interchanged.

**Third term.** For vertical $U$, $\widetilde\nabla_U\widetilde Y=\widetilde\nabla_{\widetilde Y}U+[U,\widetilde Y]$ and $[U,\widetilde Y]$ is vertical, so $\langle\widetilde\nabla_U\widetilde Y,\widetilde Z\rangle=-\frac12\langle U,[\widetilde Y,\widetilde Z]^V\rangle$. So

```math
\langle\widetilde\nabla_{[\widetilde W,\widetilde X]}\widetilde Y,\widetilde Z\rangle=\langle\nabla_{[W,X]}Y,Z\rangle\circ\pi-\tfrac12\langle[\widetilde W,\widetilde X]^V,[\widetilde Y,\widetilde Z]^V\rangle .
```

Altogether

```math
\begin{aligned}\widetilde{Rm}(\widetilde W,\widetilde X,\widetilde Y,\widetilde Z)&=Rm(W,X,Y,Z)\circ\pi-\tfrac14\langle[\widetilde X,\widetilde Y]^V,[\widetilde W,\widetilde Z]^V\rangle\\&\quad+\tfrac14\langle[\widetilde W,\widetilde Y]^V,[\widetilde X,\widetilde Z]^V\rangle+\tfrac12\langle[\widetilde W,\widetilde X]^V,[\widetilde Y,\widetilde Z]^V\rangle,\end{aligned}
```

and solving for $Rm\circ\pi$ gives O'Neill's formula. $\blacksquare$
