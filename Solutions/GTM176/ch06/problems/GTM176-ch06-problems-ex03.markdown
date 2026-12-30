# GTM176 · Problem 6-3

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**Reduction to $R=1$.** $u\mapsto Ru$ takes $\mathbb B^n(1)$ to $\mathbb B^n(R)$ and pulls $\breve g_R$ back to $R^2\breve g$: $4R^4\cdot\frac{R^2|du|^2}{(R^2-R^2|u|^2)^2}=R^2\frac{4|du|^2}{(1-|u|^2)^2}$. So $d_{\breve g_R}(Rp,Rq)=R\thinspace d_{\breve g}(p,q)$, and the right side of the formula scales in the same way.

**Reduction to $n=2$.** Let $R=1$, $p\neq q$. $\mathbb B^n$ is complete, so there is a minimizing geodesic segment from $p$ to $q$. By Proposition 5.28(c) it lies on a line through $0$ or on a circle orthogonal to $\partial\mathbb B^n$; the plane of such a circle contains $0$, because at a point $u_0$ of the intersection with the sphere the tangent of the circle is radial. So the segment is contained in $\mathbb B^n\cap\Pi$ for a 2-dimensional subspace $\Pi$ containing $p,q$ (if $n\ge2$). By a rotation, an isometry, we may take $\Pi=\mathbb R^2$. On $\mathbb B^2\subseteq\mathbb B^n$ the induced metric is that of $\mathbb B^2$. So $d_{\mathbb B^n}(p,q)=d_{\mathbb B^2}(p,q)$ ($\ge$ by the above, $\le$ because curves in $\mathbb B^2$ are curves in $\mathbb B^n$). The case $n=1$ is similarly contained in $n=2$ (a diameter is a geodesic of $\mathbb B^2$).

**The case $p=0$.** The minimizing geodesic from $0$ to $q$ is the radial segment, of length $d=\int_0^{r}\frac{2\thinspace ds}{1-s^2}=\log\frac{1+r}{1-r}$, $r=|q|$. So

```math
\cosh d=\tfrac12\Big(\frac{1+r}{1-r}+\frac{1-r}{1+r}\Big)=\frac{1+r^2}{1-r^2}=1+\frac{2r^2}{1-r^2},
```

the formula for $p=0$.

**General $p,q\in\mathbb B^2$.** By Problem 3-8 there is $A\in G$ taking $p$ to $0$, an isometry. It remains to see that $\delta(p,q)=\dfrac{|p-q|^2}{(1-|p|^2)(1-|q|^2)}$ is invariant under $G$. With $\Delta=|\alpha|^2-|\beta|^2$ and $w'=A\cdot w$:

```math
p'-q'=\frac{(\alpha p+\beta)(\bar\beta q+\bar\alpha)-(\alpha q+\beta)(\bar\beta p+\bar\alpha)}{(\bar\beta p+\bar\alpha)(\bar\beta q+\bar\alpha)}=\frac{\Delta(p-q)}{(\bar\beta p+\bar\alpha)(\bar\beta q+\bar\alpha)},\qquad1-|p'|^2=\frac{\Delta(1-|p|^2)}{|\bar\beta p+\bar\alpha|^2},
```

so $\delta(p',q')=\delta(p,q)$. Hence $\cosh d(p,q)=\cosh d(0,q')=1+2\delta(0,q')=1+2\delta(p,q)$. $\blacksquare$
