# GTM176 · Problem 8-19

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

$N$ is timelike: $\langle N,N\rangle=-1$. The general formulas of Theorems 8.2–8.9 hold for a Riemannian submanifold of a pseudo-Riemannian manifold.

**(a), (b)** follow from $\widetilde\nabla_XY=\nabla_XY+\mathrm{II}(X,Y)$, $\widetilde D_tX=D_tX+\mathrm{II}(\gamma',X)$ and $\mathrm{II}=hN$.

**(c)** $\langle\widetilde\nabla_XN,N\rangle=\frac12X\langle N,N\rangle=0$, so $\widetilde\nabla_XN$ is tangent to $M$. For $Y\in\mathfrak X(M)$, from $\langle N,Y\rangle=0$:

```math
\langle\widetilde\nabla_XN,Y\rangle=-\langle N,\widetilde\nabla_XY\rangle=-h(X,Y)\langle N,N\rangle=h(X,Y)=\langle sX,Y\rangle .
```

**(d)** By Theorem 8.5, with $\langle\mathrm{II}(W,Z),\mathrm{II}(X,Y)\rangle=-h(W,Z)h(X,Y)$,

```math
\widetilde{Rm}(W,X,Y,Z)=Rm(W,X,Y,Z)+h(W,Z)h(X,Y)-h(W,Y)h(X,Z),
```

and $\frac12(h\odot h)(W,X,Y,Z)=h(W,Z)h(X,Y)-h(W,Y)h(X,Z)$.

**(e)** $\widetilde R(W,X)Y=\widetilde\nabla_W(\nabla_XY+h(X,Y)N)-\widetilde\nabla_X(\nabla_WY+h(W,Y)N)-\widetilde\nabla_{[W,X]}Y$. The coefficient of $N$ is (by (a), (c))

```math
h(W,\nabla_XY)+W(h(X,Y))-h(X,\nabla_WY)-X(h(W,Y))-h([W,X],Y)=(\nabla_Wh)(X,Y)-(\nabla_Xh)(W,Y),
```

using $[W,X]=\nabla_WX-\nabla_XW$. So $\widetilde{Rm}(W,X,Y,N)=-\big((\nabla_Wh)(X,Y)-(\nabla_Xh)(W,Y)\big)$. The exterior covariant derivative is $(Dh)(Y,W,X)=-(\nabla_Xh)(Y,W)+(\nabla_Wh)(Y,X)$. So $\widetilde{Rm}(W,X,Y,N)=-(Dh)(Y,W,X)$. $\blacksquare$
