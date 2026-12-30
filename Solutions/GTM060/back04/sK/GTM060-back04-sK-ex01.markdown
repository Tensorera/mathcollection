# GTM060 · App. 4 K, 1

- **Statement:** [back04-ss11-k-legendre-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back04-ss11-k-legendre-manifolds.tex)
- **Status:** Solved
- **Check:** the statement that there are no self-intersections off the axes was checked numerically for $a=2$, $b=1$ and is not proved

Let the ellipse be $x=a\cos\phi$, $y=b\sin\phi$, $a\gt b\gt 0$, $w=\sqrt{a^2\sin^2\phi+b^2\cos^2\phi}$. The interior unit normal is $(-b\cos\phi,-a\sin\phi)/w$, and the curve at the distance $t$ is

```math
\gamma_t:\quad x=\Big(a-\frac{bt}w\Big)\cos\phi,\qquad y=\Big(b-\frac{at}w\Big)\sin\phi .
```

**Singular points.** With the arc length $s$ on the ellipse, unit tangent $T$, interior normal $N$ and curvature $k=1/\rho$: $\frac d{ds}(\mathbf r+tN)=(1-tk)T$. So $\gamma_t$ is singular exactly at the points where $t=\rho(\phi)$, the radius of curvature, $\rho=w^3/ab$; these are points of the evolute (the caustic). $\rho$ varies from $\rho_{\min}=b^2/a$ at the ends of the major axis to $\rho_{\max}=a^2/b$ at the ends of the minor axis, monotonically on each quarter.

If $t=\rho(s_0)$ and $\rho'(s_0)\ne0$, then with $\sigma=s-s_0$: $1-tk(s)=c\sigma+O(\sigma^2)$, $c\neq0$, and $\frac{d\gamma_t}{ds}=(c\sigma+\dots)(T_0+\sigma k_0N_0+\dots)$. So $\gamma_t-\gamma_t(s_0)=\frac c2\sigma^2T_0+\frac{ck_0}3\sigma^3N_0+\dots$ along these leading terms: a semicubical cusp, with tangent parallel to that of the ellipse at $s_0$.

If $\rho'(s_0)=0$, $\rho''(s_0)\ne0$ (the four vertices), then $1-tk=c\sigma^2+\dots$, and $\gamma_t-\gamma_t(s_0)=\frac c3\sigma^3T_0+\frac{ck_0}4\sigma^4N_0+\dots$: a point where $|N\text{-coordinate}|\sim|T\text{-coordinate}|^{4/3}$, the section of a swallowtail through its vertex.

**Transitions.**
- $0\le t\lt b^2/a$: $\gamma_t$ is a smooth closed convex curve ($1-tk\gt 0$ everywhere, and the tangent turns once).
- $t=b^2/a$: at the two points $\pm(a-b^2/a,0)$ of the major axis singularities of the type $4/3$ appear.
- $b^2/a\lt t\lt a^2/b$: four semicubical cusps, for the four values of $\phi$ with $\rho(\phi)=t$, one in each quarter; they move along the four branches of the evolute $x=\frac{a^2-b^2}a\cos^3\phi$, $y=-\frac{a^2-b^2}b\sin^3\phi$. Right after $t=b^2/a$, near each of the two points the curve has a "swallowtail": two cusps and one self-intersection.
- Self-intersections. The normal at $\phi$ meets the major axis at the distance $t=bw/a\in[b^2/a,b]$ and the minor axis at the distance $t=aw/b\in[a,a^2/b]$. So for $b^2/a\lt t\lt b$ there are two self-intersections on the major axis, at $x=\pm\frac{a^2-b^2}a\cos\phi$ with $w(\phi)=at/b$. They move to the centre and meet there at $t=b$, when the upper and the lower arcs touch at the centre. For $b\lt t\lt a$ there are no self-intersections on the axes: the curve is a four-pointed curve like an astroid. At $t=a$ the left and right arcs touch at the centre, and for $a\lt t\lt a^2/b$ there are two self-intersections on the minor axis, moving from the centre outward.
- $t=a^2/b$: at the points $(0,\pm(a^2/b-b))$ of the minor axis pairs of cusps and the self-intersections between them merge and disappear.
- $t\gt a^2/b$: $1-tk\lt 0$ everywhere. The curve is again smooth, closed and convex, with $|{\rm radius}|=t-\rho$. For $t\to\infty$ it approaches a circle of radius $t$.

(For $a=2$, $b=1$ a numerical search at $t=0.4,\ 0.6,\ 0.8,\ 0.95,\ 1.05,\ 1.5,\ 1.9,\ 2.1,\ 3,\ 3.9,\ 4.1$ gave self-intersections only on the axes and exactly in the ranges stated.) $\blacksquare$
