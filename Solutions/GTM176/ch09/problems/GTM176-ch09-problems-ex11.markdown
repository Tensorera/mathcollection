# GTM176 · Problem 9-11

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved

Let $M=\mathbb S^1\times[0,1]$. $\chi(M)=\chi(\mathbb S^1)=0$. The boundary curves are totally geodesic, so $\kappa_N=0$ on $\partial M$, and Problem 9-10 gives $\int_MK\thinspace dA=0$. So if $K$ is not identically zero, it must take both positive and negative values (a continuous function $\ge0$ or $\le0$ with integral zero vanishes).

*Examples.* The product metric $d\theta^2+dt^2$: $K\equiv0$. The metric $g=dt^2+a(t)^2d\theta^2$ with $a(t)=2+\cos2\pi t$: by the computation of Problem 8-3, $K=-\frac{a''}a=\frac{4\pi^2\cos2\pi t}{2+\cos2\pi t}$, which changes sign. The geodesic curvature of the circle $t=t_0$ is $\pm a'(t_0)/a(t_0)$, and $a'(0)=a'(1)=0$, so the boundary curves are geodesics. $\blacksquare$
