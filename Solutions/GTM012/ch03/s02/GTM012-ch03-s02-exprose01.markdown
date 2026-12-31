# GTM012 · §3.2 · Triangle inequality for $d^*$

- **Statement:** [ch03-s02-smooth-periodic-functions.tex](../../../../ConvertedLatex%28EN%29/GTM012/chapters/ch03-s02-smooth-periodic-functions.tex)
- **Status:** Solved

Write $a=d(u,v)$ and $b=d(v,w)$. The map $q(t)=t/(1+t)$ is increasing on $[0,\infty)$ since its derivative is positive. Thus
```math
d^*(u,w)\le q(a+b)=\frac a{1+a+b}+\frac b{1+a+b}
\le q(a)+q(b)=d^*(u,v)+d^*(v,w).
```
The dot over the first intermediate $v$ in the display appears spurious since the same intermediate point is used in the metric triangle inequality.
