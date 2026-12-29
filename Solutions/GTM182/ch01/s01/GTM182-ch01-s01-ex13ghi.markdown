# GTM182 · 1.XIIIghi

- **Statement:** [ch01-s01-explicit-first-order-equations.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch01-s01-explicit-first-order-equations.tex)
- **Status:** Solved

**(g)** With $u=x-y+3$ we get $u'=1-u^2$. Its solutions are $u=\pm1$, $u=\tanh(x-c)$ and $u=\coth(x-c)$. Hence

```math
y=x+2,\quad y=x+4,\quad y=x+3-\tanh(x-c),\quad y=x+3-\coth(x-c)\ \ (x>c\text{ or }x<c).
```

**(h)** $y\equiv0$ and $y\equiv1$ are solutions for $x\neq0$. Otherwise

```math
\frac{2-y}{y(y-1)}\,dy=\Big(\frac1{y-1}-\frac2y\Big)dy=\frac{2\,dx}x\ \Longrightarrow\ \frac{y-1}{y^2}=c\,x^2\quad(c\neq0).
```

Solving the quadratic equation $cx^2y^2-y+1=0$,

```math
y=\frac2{1+\sqrt{1-4cx^2}}\qquad\text{or}\qquad y=\frac2{1-\sqrt{1-4cx^2}} .
```

For $c\lt 0$ these exist for all $x\gt 0$ or all $x\lt 0$, with values in $(0,1)$ and $(-\infty,0)$ respectively. For $c\gt 0$ they exist for $0\lt |x|\lt \frac1{2\sqrt c}$, with values in $(1,2)$ and $(2,\infty)$ respectively; at the end point both tend to the forbidden value $y=2$. The first formula with $c=0$ gives $y\equiv1$.

**(i)** For $x\gt 0$ and $u=y/x$ the equation $xy'=y+\sqrt{x^2+y^2}$ becomes $xu'=\sqrt{1+u^2}$, so $\mathop{\mathrm{arsinh}}u=\log cx$ with $c\gt 0$. For $x\lt 0$ it becomes $xu'=-\sqrt{1+u^2}$, so $\mathop{\mathrm{arsinh}}u=-\log c|x|$. In both cases

```math
y=\frac12\Big(cx^2-\frac1c\Big),\qquad c>0 .
```

At $x=0$ the original equation requires $y=-|y|$, i.e. $y\le0$. The parabola satisfies it there too, so it is a solution on all of $\mathbb R$. If a solution is defined on both sides of $x=0$, continuity at $0$ forces the same $c$ on both sides, since $y(0)=-\frac1{2c}$. So these parabolas and their restrictions are all solutions. (They are confocal, with focus at the origin.)
