# GTM176 · Problem 5-6

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** $\widetilde X$ is horizontal and $d\pi(\widetilde X)=X\circ\pi$; $d\pi$ is isometric on horizontal vectors. So $\langle\widetilde X,\widetilde Y\rangle=\langle X,Y\rangle\circ\pi$.

$\widetilde X$ and $X$ are $\pi$-related, as are $\widetilde Y$ and $Y$. So $[\widetilde X,\widetilde Y]$ and $[X,Y]$ are $\pi$-related: $d\pi([\widetilde X,\widetilde Y])=[X,Y]\circ\pi$. So the horizontal part of $[\widetilde X,\widetilde Y]$ is horizontal with the projection $[X,Y]$, i.e. it is $\widetilde{[X,Y]}$.

If $W$ is vertical, it is $\pi$-related to $0$, so $[\widetilde X,W]$ is $\pi$-related to $[X,0]=0$, i.e. vertical.

**(b)** Use Koszul's formula (5.9),

```math
2\langle\nabla_XY,Z\rangle=X\langle Y,Z\rangle+Y\langle Z,X\rangle-Z\langle X,Y\rangle-\langle Y,[X,Z]\rangle-\langle Z,[Y,X]\rangle+\langle X,[Z,Y]\rangle .
```

*Horizontal part.* For a lift $\widetilde Z$: $\widetilde X\langle\widetilde Y,\widetilde Z\rangle=\widetilde X(\langle Y,Z\rangle\circ\pi)=(X\langle Y,Z\rangle)\circ\pi$, and $\langle\widetilde Y,[\widetilde X,\widetilde Z]\rangle=\langle\widetilde Y,\widetilde{[X,Z]}\rangle=\langle Y,[X,Z]\rangle\circ\pi$, etc. So $\langle\widetilde\nabla_{\widetilde X}\widetilde Y,\widetilde Z\rangle=\langle\nabla_XY,Z\rangle\circ\pi=\langle\widetilde{\nabla_XY},\widetilde Z\rangle$. As the lifts $\widetilde Z$ span the horizontal spaces, $(\widetilde\nabla_{\widetilde X}\widetilde Y)^H=\widetilde{\nabla_XY}$.

*Vertical part.* For vertical $W$: $\langle\widetilde Y,W\rangle=\langle W,\widetilde X\rangle=0$; $W\langle\widetilde X,\widetilde Y\rangle=W(\langle X,Y\rangle\circ\pi)=0$; $\langle\widetilde Y,[\widetilde X,W]\rangle=0$ and $\langle\widetilde X,[W,\widetilde Y]\rangle=0$ by (a). So $2\langle\widetilde\nabla_{\widetilde X}\widetilde Y,W\rangle=-\langle W,[\widetilde Y,\widetilde X]\rangle=\langle[\widetilde X,\widetilde Y],W\rangle$. So $(\widetilde\nabla_{\widetilde X}\widetilde Y)^V=\frac12[\widetilde X,\widetilde Y]^V$. $\blacksquare$
