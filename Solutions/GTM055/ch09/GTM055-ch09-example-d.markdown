# Chapter 9 · Example D.

**Label:** Example D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L397)

**Status:** Solved

For measurable $f\ge0$ the subgraph $R_f$ is the countable union of $[0,q)\times\{f>q\}$ over positive rational $q$. Conversely its section at $t\ge0$ is $\{f>t\}$, so measurability of the subgraph implies that of $f$. The section at $y$ in the other direction has length $f(y)$. Tonelli therefore gives $(\mu\times v)(R_f)=\int f\,dv$, including infinity, which proves the finiteness assertion.

For a construction independent of an already defined integral on $Y$, obtain the product measure from the rectangle premeasure by the outer-measure construction of G. Define $I(f)$ as the measure of $R_f$. For a nonnegative simple function with disjoint level sets it is the sum of the levels times their measures. If $f_n\uparrow f$, then $R_{f_n}\uparrow R_f$, so $I(f_n)\uparrow I(f)$. Increasing simple approximations now give additivity and nonnegative homogeneity from the simple case. On real measurable $u$ with $I(|u|)<\infty$ put $L(u)=I(u^+)-I(u^-)$. The identity $(u+w)^++u^-+w^-=(u+w)^-+u^++w^+$ proves additivity, and the other linearity and domination properties follow directly. Its indicator values recover $v$.

For the convergence axiom, monotone continuity gives Fatou's inequality by applying it to the increasing tail infima. If $u_n\to u$ pointwise and $I(|u_n-u_m|)\to0$, then $I(|u_n-u|)\le\liminf_m I(|u_n-u_m|)$. This is finite for large $n$ and tends to zero, proving integrability of $u$ and convergence of $L(u_n)$. Finally another such integral agrees on integrable simple functions, and dominated simple approximations give agreement on the entire domain.
