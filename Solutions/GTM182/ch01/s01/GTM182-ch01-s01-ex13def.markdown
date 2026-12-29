# GTM182 · 1.XIIIdef

- **Statement:** [ch01-s01-explicit-first-order-equations.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch01-s01-explicit-first-order-equations.tex)
- **Status:** Solved

**(d)** Separating, $ye^{y^2}dy=\dfrac{dx}{x(x+2)}$, so $\frac12e^{y^2}=\frac12\log\frac x{x+2}+\text{const}$. With $y(2)=0$,

```math
e^{y^2}=1+\log\frac{2x}{x+2},\qquad y=\pm\sqrt{\log\Big(1+\log\frac{2x}{x+2}\Big)} .
```

The right side of the equation is not defined at $y=0$, so the initial value has to be taken as a limit. The radicand is positive exactly for $x\gt 2$. So there are two solutions, one for each sign. Each exists for $2\lt x\lt \infty$, is continuous on $[2,\infty)$ with $y(2)=0$, and has $|y'|\to\infty$ as $x\to2+$. Both are bounded, $y\to\pm\sqrt{\log(1+\log2)}$ as $x\to\infty$. Together they form one smooth curve $x=x(y)$, which touches the line $x=2$ at $(2,0)$.

**(e)** $\log|\log y|=\log\tan\frac x2+\text{const}$ on $(0,\pi)$, and $y(\pi/2)=e^e$ gives $\log y=e\tan\frac x2$:

```math
y=\exp\Big(e\tan\frac x2\Big),\qquad 0<x<\pi .
```

This is the maximal interval: the equation is singular at $x=0$ (where $y\to1$), and $y\to\infty$ as $x\to\pi-$.

**(f)** $\cos^2y\thinspace dy=\cos x\thinspace dx$ gives, with $y(\pi)=\frac\pi4$,

```math
2y+\sin2y=4\sin x+\frac\pi2+1 .
```

The function $G(y)=2y+\sin 2y$ maps $[-\frac\pi2,\frac\pi2]$ strictly increasingly onto $[-\pi,\pi]$, and $\cos y\ne0$ requires $|y|\lt \frac\pi2$. The right side is always larger than $-\pi$, since $-4+\frac\pi2+1\gt -\pi$. It is smaller than $\pi$ exactly for $\sin x\lt \delta:=\frac{\pi-2}8\approx0.1427$. The maximal interval around $x=\pi$ is therefore

```math
\pi-\arcsin\frac{\pi-2}8<x<2\pi+\arcsin\frac{\pi-2}8 ,
```

about $(2.998,\thinspace 6.426)$. At both ends $y\to\frac\pi2$ and $y'$ is unbounded.
