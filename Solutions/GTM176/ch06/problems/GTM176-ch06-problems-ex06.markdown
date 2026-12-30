# GTM176 · Problem 6-6

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Partial
- **Statement issue:** with the definition as printed (only one convex ball of radius $\varepsilon$ centered at $x$ is required) the usual proof does not work, because a geodesically convex ball may contain smaller geodesic balls that are not convex. We prove the statement for the usual definition: $\mathop{\mathrm{conv}}(x)$ is the supremum of all $\varepsilon$ such that $B_\varepsilon(x)$ is a geodesic ball and every metric ball $B_\delta(y)\subseteq B_\varepsilon(x)$ with $d_g(x,y)+\delta\le\varepsilon$ is a geodesically convex geodesic ball
- **Check:** the statement for the printed definition is neither proved nor disproved here

**With the modified definition.** Let $E(x)$ be the set of $\varepsilon\gt 0$ such that for all $y\in M$, $\delta\gt 0$ with $d_g(x,y)+\delta\le\varepsilon$ the ball $B_\delta(y)$ is a geodesically convex geodesic ball, and $\mathop{\mathrm{conv}}(x)=\sup E(x)$. If $\varepsilon\in E(x)$ and $0\lt \varepsilon'\lt \varepsilon$, then $\varepsilon'\in E(x)$.

*It is positive.* By Theorem 6.17 and its proof (Problem 6-5) $\varepsilon$ can be chosen uniformly for centers near $x$: the condition in Problem 6-5(b) is that $\partial_t^2\big(d_g(y,\exp_q(tv))^2\big)\gt 0$ for $q\in B_\varepsilon(y)$, $|v|=1$, $|t|\lt 2\varepsilon$, and this function depends smoothly also on $y$ and equals $2$ for $q=y$, $t=0$. So there is $\varepsilon\gt 0$ such that $B_\delta(y)$ is a geodesically convex geodesic ball for all $y$ with $d_g(x,y)\le\varepsilon$ and $\delta\le\varepsilon$. So $\varepsilon\in E(x)$.

*It is continuous.* Suppose $M$ is connected (on a disconnected $M$ consider components). Let $x,x'\in M$, $r=d_g(x,x')$, and let $\varepsilon\in E(x)$ with $\varepsilon\gt r$. If $d_g(x',y)+\delta\le\varepsilon-r$, then $d_g(x,y)+\delta\le r+d_g(x',y)+\delta\le\varepsilon$, so $B_\delta(y)$ is a geodesically convex geodesic ball. So $\varepsilon-r\in E(x')$. Hence $\mathop{\mathrm{conv}}(x')\ge\mathop{\mathrm{conv}}(x)-d_g(x,x')$ (trivially true if $\mathop{\mathrm{conv}}(x)\le r$). So if $\mathop{\mathrm{conv}}$ is infinite at one point, it is infinite everywhere; otherwise, interchanging $x$ and $x'$,

```math
|\mathop{\mathrm{conv}}(x)-\mathop{\mathrm{conv}}(x')|\le d_g(x,x'),
```

and $\mathop{\mathrm{conv}}$ is continuous.

**The printed definition.** Let $C(x)$ be the set of $\varepsilon$ such that $B_\varepsilon(x)$ itself is a geodesically convex geodesic ball. The function $\sup C(x)$ is at least the modified $\mathop{\mathrm{conv}}(x)$, but $C(x)$ need not be an interval, and the convexity of $B_\varepsilon(x)$ does not imply the convexity of $B_{\varepsilon-r}(x')$ for $r=d_g(x,x')$ (this would need that spheres inside a convex ball without conjugate points have nonnegative principal curvatures, which fails in general, since a manifold can have focal points without having conjugate points). So the inequality above is not available. What remains open here is whether $\sup C(x)$ is continuous on every Riemannian manifold.
