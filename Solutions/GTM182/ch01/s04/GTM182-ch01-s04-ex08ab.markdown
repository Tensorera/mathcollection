# GTM182 · 4.VIIIab

- **Statement:** [ch09-s04-implicit-first-order-differential-equations.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch09-s04-implicit-first-order-differential-equations.tex)
- **Status:** Solved

*All solutions of a Clairaut equation $y=xy'+g(y')$ with $g\in C^2$, $g''\neq0$.* Let $y$ be a $C^1$ solution on an interval and $p=y'$. Near a point where $x+g'(p(x))\neq0$, the implicit function theorem applied to $xp+g(p)-y(x)=0$ shows that $p\in C^1$. Differentiating, $p=p+(x+g'(p))p'$, so $p'=0$. So on each component of the open set $\lbrace x+g'(p(x))\neq0\rbrace$ the solution is a line $y=cx+g(c)$. Such a component can end only at the point $x_c=-g'(c)$, so it has at most one end point inside the interval. On the rest, $x=-g'(p)$, and $y$ is the envelope. So a solution is a line, or the envelope, or an arc of the envelope continued at one or both ends by its tangent line.

**(a)** $g(p)=-\sqrt{p-1}$, $p\ge1$. The lines are

```math
y=cx-\sqrt{c-1},\qquad c\ge1 .
```

The envelope: $x=-g'(p)=\dfrac1{2\sqrt{p-1}}$ gives $\sqrt{p-1}=\dfrac1{2x}$ with $x\gt 0$, and

```math
y=\phi(x)=x\Big(1+\frac1{4x^2}\Big)-\frac1{2x}=x-\frac1{4x},\qquad x>0 .
```

The line with $c\gt 1$ touches it at $x_c=\dfrac1{2\sqrt{c-1}}$. The line $y=x$ ($c=1$) is its asymptote. All solutions are the lines, $\phi$, and the combinations

```math
\text{tangent at }x_a\ (x\le x_a),\quad\phi\ (x_a\le x\le x_b),\quad\text{tangent at }x_b\ (x\ge x_b)
```

with $0\lt x_a\le x_b$, where either tangent piece may be absent. The argument above applies where $p\gt 1$. If $p=1$ at some point, then $p\equiv1$: on a component of $\lbrace p\gt 1\rbrace$ the solution is one of the combinations, and $p$ does not tend to $1$ at a finite point there.

**(b)** $g(p)=p^2$. The lines are $y=cx+c^2$, $c\in\mathbb R$. The envelope is $x=-2p$, $y=-p^2$, that is

```math
y=-\frac{x^2}4,\qquad x\in\mathbb R .
```

The line with slope $c$ touches it at $x_c=-2c$. All solutions are the lines, the parabola, and arcs of the parabola continued at one or both ends by the tangent.

*Sketch:* in both cases the lines are the tangents of the envelope. In (b) they fill the region above the parabola $y=-x^2/4$ (two lines through each point), and no solution enters the region below it.
