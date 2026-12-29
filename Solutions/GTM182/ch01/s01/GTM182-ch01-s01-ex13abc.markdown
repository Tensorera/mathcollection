# GTM182 · 1.XIIIabc

- **Statement:** [ch01-s01-explicit-first-order-equations.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch01-s01-explicit-first-order-equations.tex)
- **Status:** Solved

In all three cases $g(y)=0$ only at isolated values, and between these values separation of variables gives all solutions, up to translation in $x$. A solution through a point $(\xi,\eta)$ with $g(\eta)\ne0$ is locally unique. So only the zeros of $g$ have to be examined.

**(a)** $y'=3|y|^{2/3}\ge0$. For $y\neq0$ we get $y=(x-c)^3$, and $y\equiv0$ is a solution. Solutions are increasing. All solutions defined on $\mathbb R$ are

```math
y(x)=\begin{cases}(x-a)^3&x<a\\0&a\le x\le b\\(x-b)^3&x>b\end{cases}\qquad(-\infty\le a\le b\le\infty),
```

where a branch is absent if $a=-\infty$ or $b=\infty$. Every solution is a restriction of one of these. *Sketch:* cubic parabolas shifted along the $x$-axis, cut at the inflection point, with a piece of the axis inserted. The initial value problem is not locally unique exactly at the points $(\xi,0)$: $y\equiv0$ and $y=(x-\xi)^3$ both pass through each of them.

**(b)** $y'=3(\mathop{\mathrm{sgn}}y)|y|^{2/3}$. Now $|y|$ is increasing. All solutions on $\mathbb R$ are

```math
y\equiv0,\qquad y(x)=\begin{cases}0&x\le b\\\pm(x-b)^3&x>b\end{cases}\quad(b\in\mathbb R).
```

*Sketch:* from each point of the axis one half-parabola goes up to the right and one goes down to the right. The points of non-uniqueness are again the $(\xi,0)$. (To the left, the solution through $(\xi,0)$ is unique.)

**(c)** $y'=\sqrt{|y|(1-y)}\ge0$, $y\le1$. Constant solutions are $y\equiv0$ and $y\equiv1$. For $0\lt y\lt 1$ put $y=\sin^2\theta$ with $0\lt \theta\lt \frac\pi2$; the equation becomes $\theta'=\frac12$. For $y\lt 0$ put $y=-\sinh^2\theta$ with $\theta\gt 0$; it becomes $\theta'=-\frac12$. All solutions on $\mathbb R$ other than $y\equiv 1$ are

```math
y(x)=\begin{cases}-\sinh^2\frac{x-a}2&x<a\\0&a\le x\le b\\\sin^2\frac{x-b}2&b<x<b+\pi\\1&x\ge b+\pi\end{cases}\qquad(-\infty\le a\le b\le\infty,\ (a,b)\neq(-\infty,-\infty)).
```

*Sketch:* curves rising from $-\infty$ to the axis, resting there, rising along half a cosine wave of width $\pi$ to the line $y=1$, and staying there. The initial value problem is not locally unique exactly at the points $(\xi,0)$ and $(\xi,1)$. At $(\xi,1)$ the solution is unique to the right, but not to the left: $y\equiv1$ and $\sin^2\frac{x-\xi+\pi}2$ both end there.
