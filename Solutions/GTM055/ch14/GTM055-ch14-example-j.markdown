# Chapter 14 · Example J.

**Label:** Example J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L663)

**Status:** Solved

The compact sets $L_n$ have increasing interiors covering $X$, so every compact $K$ is contained in some $L_n$ by a finite subcover. Thus the suprema over $L_n$ form a countable separating family inducing compact convergence. A sequence Cauchy for every such supremum converges uniformly on each $L_n$ to a continuous limit there. Uniqueness on overlaps gives a function $f$ on $X$, continuous because every point has a neighborhood in one of the $L_n$. The convergence holds for every compact supremum. Proposition 14.9 proves the Fréchet assertion.

If $X$ is not $\sigma$-compact and there were a countable zero-neighborhood base, choose a basic compact-convergence neighborhood inside each member. The finitely many compact sets involved in the first $n$ choices have compact union $H_n$. Choose $x_0\notin\bigcup_n H_n$. Local compactness and Hausdorff separation give continuous $f_n$ equal to one at $x_0$ and zero on $H_n$. Then $f_n$ eventually belongs to every chosen basic neighborhood, yet it fails to converge to zero at $x_0$, a contradiction. This also repairs the printed argument, where vanishing only on $K_n$ would not ensure convergence for every earlier pseudonorm unless the compact sets were nested.
