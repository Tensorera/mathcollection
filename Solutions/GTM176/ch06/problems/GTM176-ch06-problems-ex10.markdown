# GTM176 · Problem 6-10

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**Complete $\Rightarrow$ infinite length.** Let $M$ be complete and $\gamma:[0,b)\to M$ a regular curve of finite length $L$. Then $\gamma$ lies in the closed ball $\overline B_L(\gamma(0))$, which is compact by the Hopf–Rinow theorem. So $\gamma$ does not diverge to infinity.

**Not complete $\Rightarrow$ there is a diverging curve of finite length.** By Hopf–Rinow $M$ is not geodesically complete, so there is a unit-speed geodesic $\gamma:[0,b)\to M$, $b\lt \infty$, which cannot be extended to a geodesic beyond $b$. Its length is $b\lt \infty$. It diverges to infinity: otherwise there are a compact set $K$ and $t_i\nearrow b$ with $\gamma(t_i)\in K$. Passing to a subsequence, $\gamma(t_i)\to q\in K$. Let $W$ be a uniformly normal neighborhood of $q$, with $\delta\gt 0$ such that all unit-speed geodesics starting at points of $W$ are defined at least on $(-\delta,\delta)$. For $i$ large, $\gamma(t_i)\in W$ and $b-t_i\lt \delta$. So the geodesic with initial velocity $\gamma'(t_i)$ extends $\gamma$ to $[0,t_i+\delta)$, beyond $b$, a contradiction. $\blacksquare$
