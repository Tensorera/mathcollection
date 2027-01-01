# Chapter 17 · Example N.

**Label:** Example N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L932-L943)

**Status:** Solved

Use identical tags for both mappings. Only intervals tagged at $t_0$ can contribute to the difference. If $t_0$ lies inside a single partition interval, its increment has modulus at most $2\varepsilon$ by continuity at $t_0$ and the mesh bound. If $t_0$ is a partition point, at most two adjacent intervals contribute, each with increment of modulus at most $\varepsilon$. In either case the total modulus of contributing increments is at most $2\varepsilon$. Since $\|\Phi(t_0)-\Psi(t_0)\|\le2M$, the sums differ by at most $4M\varepsilon$. The argument is symmetric and applies to every choice of tags, so integrability and the integral are preserved. Iteration proves the finite-change assertion.

For the step mapping, assume continuity of $\alpha$ at every partition point including $a$. On each closed piece replace the endpoint values by its constant interior value $v_i$. The preceding result and Example M give integral $(\alpha(t_i)-\alpha(t_{i-1}))v_i$ on that piece. Joining pieces at continuity points by the tagged-sum splitting argument of Proposition 17.17 gives the required sum.

The printed condition lists only $i=1,\ldots,N$, omitting continuity at $a=t_0$. Without it the assertion about arbitrary endpoint values is false. On $[0,1]$ take $\alpha(0)=0$, $\alpha(t)=1$ for $t>0$, and $\Sigma(0)=1$, $\Sigma(t)=0$ for $t>0$. The only nonzero increment is on the first interval. Tagging it at zero gives sum one and tagging it in the interior gives zero, independently of mesh. Thus the integral need not exist. Continuity at $a$, or fixing the first endpoint to its interior value, repairs this defect.
