# Chapter 18 · Example F (The disc algebra).

**Label:** Example F (The disc algebra).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L675-L681)

**Status:** Solved

An analytic function on $D$ admitting a continuous extension to $\overline D$ determines a unique such extension because $D$ is dense. This identifies those extensions with $A(\overline D)$. Let $f$ be one of them and set $f_s(z)=f(sz)$ for $0<s<1$. Since $|sz-z|\le1-s$ on the closed disk, uniform continuity gives $\|f_s-f\|_\infty\to0$ as $s\uparrow1$.

Write the Taylor series as $f(z)=\sum_{n\ge0}\alpha_n z^n$ on $D$. The converted $\lambda_n$ at line 675 denotes $\lambda^n$. For fixed $s<1$, absolute convergence at radius $s$ implies uniform convergence of $\sum_n\alpha_ns^nz^n$ on the closed unit disk by the numerical majorant $\sum_n|\alpha_n|s^n$. Its sum is $f_s$. Thus each $f_s$ belongs to $P(\overline D)$, and closedness puts $f$ there too. Proposition 18.11 gives the reverse inclusion. Affine invariance extends the equality to every closed disk of positive radius, and a singleton is immediate.
