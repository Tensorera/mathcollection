# Chapter 14 · Example D.

**Label:** Example D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L354-L420)

**Status:** Solved

Extend $\varphi$ to bounded functions with unchanged norm by Hahn–Banach, calling the extension $\varphi_0$. Set $\alpha(0)=0$ and $\alpha(t)=\varphi_0(\chi_{[0,t]})$ for $t>0$. For a partition $0=t_0<\cdots<t_N=1$, use $I_1=[0,t_1]$ and $I_j=(t_{j-1},t_j]$ thereafter. Then $\Delta_j\alpha=\varphi_0(\chi_{I_j})$. Choose unit scalars $u_j$ rotating these increments to their moduli. Since $\|\sum_j u_j\chi_{I_j}\|_\infty=1$, the sum of the moduli is at most $\|\varphi\|$. Thus the variation $V$ is at most this norm.

For continuous $f$ and tags in the partition intervals, the step function taking the tagged values on $I_j$ differs from $f$ by at most its modulus of continuity at the mesh. Applying $\varphi_0$ gives convergence of the Stieltjes sums to $\varphi(f)$. The estimate on sums gives $|\varphi(f)|\leq V\|f\|_\infty$, proving $V=\|\varphi\|$.

Conversely, for any bounded-variation integrator a tagged sum and a sum on a refinement differ by at most $V$ times the modulus of continuity at the original mesh. Comparing two sums through a common refinement proves existence of the integral. The sums give linearity in both arguments and the bound $\|\varphi_\alpha\|\leq V$. For $0<c<1$ the function $\alpha=\chi_{\{c\}}$ has variation two but induces the zero functional. A partition missing $c$ gives zero, and one containing it gives two opposite increments multiplying tagged values tending to the same $f(c)$. This proves the failure of injectivity.
