# GTM027 · Chapter 6 · K

- **Statement:** [ch06-ex01-problems.tex, K](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch06-ex01-problems.tex)
- **Status:** Solved

(a) Use $f=0$ if the complement is empty. Otherwise distance to that closed set is positive on $U$ and continuous by the triangle inequality. Adding the pullback pseudometric to $d$ gives a metric inducing the same topology by continuity and domination. A Cauchy sequence tends in $d$ to a point of $X$, and its reciprocal distances are bounded, excluding a limit outside $U$. Thus it converges in the new metric.

(b) In the product of the complete open pieces the common-coordinate diagonal is closed since equality in ambient $X$ is closed and inclusions continuous. It is homeomorphic to the intersection by projection and diagonal insertion. A complete product metric is $\sum_{n\ge0}2^{-n-1}\min(1,d_n^*)$ since Cauchy sequences converge coordinatewise and the uniform tail bound upgrades coordinate convergence to metric convergence and gives the product topology. Closed subspaces inherit completeness.

(c) For $n\ge1$ take the union $U_n$ of opens whose traces on $Y$ have image diameter below $1/n$. Continuity puts $Y$ inside every $U_n$. At a point in their intersection choose a net from dense $Y$ tending there. Its image is Cauchy by these diameter bounds, hence converges in $Z$. Applying the continuous inverse gives a limit in $Y$, equal to the original point by Hausdorffness.

For any metric embedding of a completely metrizable space apply (c) inside its closure. Relative opens lift to ambient opens and the closure is itself a countable intersection of open distance neighborhoods (empty case immediate). Conversely embed an absolute $G_\delta$ in the completion of any compatible metric and use (b).
