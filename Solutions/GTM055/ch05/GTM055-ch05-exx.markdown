# Chapter 5 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L364-L400) · [Winding-number properties](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L607-L609)

**Status:** Solved

Write $J$ for the range of the Jordan loop. We use the Jordan curve theorem, including that $J$ is the common boundary of the bounded and unbounded complementary components. We first establish the local winding jump directly, which will also determine the orientation consistently across the finitely many corners.

**(i)** Translate and rotate the plane so that the chosen point is $0$ and the positively directed tangent is the positive real axis. These transformations preserve the winding integral after the corresponding change of variable. Regularity and the real inverse function theorem make a small oriented portion of the curve a graph $z=x+i h(x)$ with $x$ increasing, $h(0)=h'(0)=0$ and $h$ continuously differentiable. By injectivity and compactness of the complementary parameter arc, a sufficiently small rectangle about zero meets no other portion of $J$. Shrink the rectangle so the graph crosses it from left to right without touching the horizontal sides. Its complement there consists of the two connected open regions above and below the graph. Each lies in one global complementary component. Both global components meet the rectangle because zero is on the boundary of each, so the two regions belong to different components. Short opposite normal segments therefore lie in the two different components, as claimed.

**Local winding jump.** In these same coordinates choose $a>0$ so the graph portion $-a\le x\le a$ is as above. The remainder of the curve stays a positive distance from zero. For small $s>0$ subtract the winding integrals at $is$ and $-is$. The contribution of the remainder tends to zero by uniform convergence of the kernel difference there and finite length. The graph contribution to the difference is

```math
\frac1{2\pi i}\int_{-a}^a\frac{2is(1+i h'(x))}{(x+i h(x)-is)(x+i h(x)+is)}\,dx.
```

Put $x=su$. Since $h'(0)=0$, for fixed $u$ we have $h(su)/s\to0$ and $h'(su)\to0$. The resulting integrand, extended by zero outside $[-a/s,a/s]$, tends pointwise to $1/(\pi(1+u^2))$. For domination shrink $a$ so $|h(x)|\le|x|/2$ and $|h'(x)|\le1/2$. When $|u|\le1$, both scaled denominators $u+i h(su)/s\pm i$ have modulus at least $1/2$. When $|u|>1$ each has modulus at least $|u|$. These bounds give an integrable majorant which is constant on $[-1,1]$ and a constant times $u^{-2}$ outside. Dominated convergence gives the limit $\int_{\mathbb R}du/(\pi(1+u^2))=1$. Since each short half-normal belongs to a single component and winding is constant there, the difference is already exactly one. Thus the winding on the left of the oriented tangent exceeds the winding on its right by one.

**(ii)** The unit tangent $T$ is continuous on a smooth open piece. The inward unit normal is either $iT$ or $-iT$, and the determinant with rows $T$ and the inward normal is respectively $+1$ or $-1$. The local graph description keeps the interior on the same side for nearby parameter values, so this sign is locally constant and hence constant on the connected open piece. Equivalently the local jump just proved says that this sign is the winding number of the interior, because the exterior winding number is zero.

For the geometric observation in the hint, at a smooth right-hand starting point rotate the right derivative to the positive real axis. Immediately to its right the real coordinate increases strictly and the graph lies strictly between the two stated rays, since its slope tends to zero. The triangle's opposite edge is a line of fixed positive real coordinate proportional to $s_0$. The graph meets it exactly once for small $s_0$. Compactness and injectivity exclude any later return of the rest of the arc to the small triangle when the starting point is not the initial endpoint of the closed loop. At the initial endpoint the final parameter $b$ also maps to the vertex, so the literal single-interval assertion in line 376 requires excluding that repeated endpoint or using the cyclic parameter convention. For the circle assertion at any interior parameter $t'$, including a corner, on either adjacent smooth side put $v_\pm=\gamma'(t'\pm)\ne0$. Then

```math
\frac{d}{dt}|\gamma(t)-\gamma(t')|^2=2\operatorname{Re}\big((\gamma(t)-\gamma(t'))\overline{\gamma'(t)}\big)=2(t-t')|v_\pm|^2+o(|t-t'|).
```

Thus distance strictly decreases to the center from the left and increases from it on the right. The rest of the curve stays away by compactness and injectivity. Every sufficiently small closed disk therefore cuts out exactly the asserted interval.

**(iii)** The interior is connected, so its winding number has one value $k$ on all of $\Delta$. At every interior point of any smooth piece the local jump calculation gives $k=1$ when the inward side is left and $k=-1$ when it is right. Thus the sign is identical on all smooth pieces, regardless of the corners between them. In particular one positive subarc forces all to be positive.

**(iv)** With positive orientation the interior is left of the directed tangent, so the jump from the exterior value zero is $+1$. Therefore $w_\gamma\equiv1$ throughout $\Delta$. In the opposite orientation it is $-1$. This direct kernel calculation proves the conclusion without the auxiliary cutting arcs of the final hint.
