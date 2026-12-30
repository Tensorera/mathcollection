# GTM176 · Problem 5-4

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** The metric is $g=dt^2+a(t)^2d\theta^2$ (Exercise 2.22; unit speed). $g_{tt}=1$, $g_{t\theta}=0$, $g_{\theta\theta}=a^2$, and the only nonzero derivative is $\partial_tg_{\theta\theta}=2aa'$. By (5.10)

```math
\Gamma^t_{\theta\theta}=-\tfrac12\partial_tg_{\theta\theta}=-a\,a',\qquad\Gamma^\theta_{t\theta}=\Gamma^\theta_{\theta t}=\frac{1}{2a^2}\cdot2aa'=\frac{a'}a,
```

and all others are zero.

**(b)** The geodesic equations are $\ddot t=aa'\thinspace \dot\theta^2$, $\ddot\theta=-2\frac{a'}a\dot t\dot\theta$. The curve $t(s)=s$, $\theta(s)=\theta_0$ satisfies them. So each meridian is the image of a geodesic.

**(c)** Let the latitude circle $t=t_0$ be the image of a geodesic; it can be parametrized as $t(s)=t_0$, $\theta(s)$ with constant speed $a(t_0)|\dot\theta|$, so $\dot\theta=c\neq0$. The second equation is satisfied and the first gives $0=a(t_0)a'(t_0)c^2$, i.e. $a'(t_0)=0$. Conversely if $a'(t_0)=0$, $\theta=cs$ is a geodesic. So the condition is $a'(t_0)=0$: the tangent to the generating curve at this point is parallel to the $z$-axis (the distance to the axis is stationary). $\blacksquare$
