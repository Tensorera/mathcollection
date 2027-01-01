# Chapter 19 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L221-L235)

**Status:** Solved

**(i)** For primary convergence set $u_N=\sum_{n=0}^N a_nx_n$ and $v_M=\sum_{n=1}^M a_{-n}x_{-n}$, with $v_0=0$. Both sequences converge. If $r=\sup_{M,N}\|u_N+v_M\|$ and $b=\max(\sup_N\|u_N\|,\sup_M\|v_M\|)$, then $r\le2b$ and $b\le2r$, since $u_N$ is obtained with $M=0$ and $v_M=(u_0+v_M)-u_0$. The map $a\mapsto(u,v)$ is injective, and its image in $c(E)\times c(E)$ is closed. Indeed the conditions $v_0=0$, $u_0\in\mathbb Cx_0$, $u_n-u_{n-1}\in\mathbb Cx_n$ and $v_n-v_{n-1}\in\mathbb Cx_{-n}$ for $n\ge1$ are closed and suffice by telescoping. Thus $b$ is complete and the equivalent supremum $r$, which satisfies homogeneity and the triangle inequality, is a complete norm. Differences of adjacent rectangles give $|a_n|\|x_n\|\le2r$ for every $n$.

In the Cauchy convention set $s_N=\sum_{|n|\le N}a_nx_n$. The image in $c(E)$ consists exactly of sequences with $s_0\in\mathbb Cx_0$ and $s_n-s_{n-1}\in\operatorname{span}\{x_n,x_{-n}\}$ for $n>0$. These are closed finite-dimensional constraints. Independence gives unique recovery of each pair of coefficients. Thus the stated supremum is a complete norm. The two coordinate maps on each of these two-dimensional spaces are continuous, and $\|s_n-s_{n-1}\|\le2\sup_N\|s_N\|$. Consequently each individual scalar coordinate is bounded on the coefficient space.

**(ii)** In either convention summation is a bounded linear map of norm at most one from the appropriate Banach coefficient space to $E$. For a basis this map is bijective, so its inverse is bounded. Composing that inverse with the coordinate maps proves that every $\alpha_n$ belongs to $E^*$ in both conventions. In particular $f_n=\alpha_n+\alpha_{-n}$ is bounded, including $f_0=2\alpha_0$. The bilateral versions of Theorem 19.8 therefore give continuous linear coordinates and the unique expansion $x=\sum_{n\in\mathbb Z}\alpha_n(x)x_n$ in the specified sense.
