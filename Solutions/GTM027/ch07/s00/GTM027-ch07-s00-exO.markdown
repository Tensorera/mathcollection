# GTM027 · Chapter 7 · O

- **Statement:** [ch07-ex01-problems.tex, O](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch07-ex01-problems.tex)
- **Status:** Solved

(a) Start with residual $r_0=f$ and $M_n=(2/3)^n$. For $|r_n|\le M_n$ on $A$ the sets where $r_n\le-M_n/3$ and $r_n\ge M_n/3$ are disjoint closed in $X$ because $A$ is closed. By Urysohn choose continuous $u_n:X\to[-M_n/3,M_n/3]$ attaining the respective endpoints on those sets. There subtraction leaves magnitude at most $2M_n/3$, and between thresholds the same follows by the triangle inequality. Thus $r_{n+1}=r_n-u_n|_A$ satisfies the next bound. Since $\sum M_n/3=1$, the series of corrections converges uniformly to a continuous function valued in the required interval. Vanishing residuals give the extension.
