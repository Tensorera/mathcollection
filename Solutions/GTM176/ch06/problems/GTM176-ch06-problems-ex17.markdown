# GTM176 · Problem 6-17

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

Let $\mathcal C$ be a nontrivial free homotopy class of loops $[0,1]\to M$, which we regard as maps of the circle $\mathbb R/\mathbb Z$, and $\rho=\mathop{\mathrm{inj}}(M)\gt 0$ (Lemma 6.16). $\mathcal C$ contains admissible loops (piecewise geodesic approximations, homotopic by Problem 6-16(b)). Let $L$ be the infimum of the lengths of admissible loops in $\mathcal C$.

**$L\gt 0$.** A loop of length $\lt \rho$ lies in the geodesic ball $B_\rho(\sigma(0))$, which is contractible, so it is freely homotopic to a constant loop. So $L\ge\rho$.

**A limit loop.** Let $\sigma_i\in\mathcal C$ be admissible with $L_g(\sigma_i)\to L$, parametrized with constant speed on $[0,1]$. Then $d_g(\sigma_i(s),\sigma_i(t))\le L_g(\sigma_i)|s-t|\le(L+1)|s-t|$ for large $i$. $M$ is compact, so by the Arzelà–Ascoli theorem a subsequence converges uniformly to a loop $\sigma$ with $d_g(\sigma(s),\sigma(t))\le L|s-t|$. For large $i$, $d_g(\sigma_i(t),\sigma(t))\lt \rho$ for all $t$, so by Problem 6-16(b), with $B$ the circle, $\sigma$ is homotopic to $\sigma_i$ through loops. So $\sigma\in\mathcal C$.

**A broken geodesic.** Choose an integer $N\gt 4(L+1)/\rho$ and let $\widehat\sigma$ be the loop consisting of the minimizing geodesic segments from $\sigma(\frac kN)$ to $\sigma(\frac{k+1}N)$, each parametrized with constant speed on $[\frac kN,\frac{k+1}N]$. For $t$ in this interval both $\sigma(t)$ and $\widehat\sigma(t)$ are at a distance at most $L/N\lt \rho/2$ from $\sigma(\frac kN)$. So $d_g(\sigma(t),\widehat\sigma(t))\lt \rho$ and $\widehat\sigma\in\mathcal C$. Its length is

```math
L_g(\widehat\sigma)=\sum_kd_g\big(\sigma(\tfrac kN),\sigma(\tfrac{k+1}N)\big)\le L .
```

So $L_g(\widehat\sigma)=L$: $\widehat\sigma$ has minimum length in $\mathcal C$, it is admissible (constant segments, if any, are deleted; $L\gt 0$).

**$\widehat\sigma$ is a closed geodesic.** Parametrize $\widehat\sigma$ by arc length as a periodic curve on $\mathbb R$ with period $L$. We show that it is locally minimizing near every $t_0\in\mathbb R$, also at the base point. Let $J$ be an interval around $t_0$ of length less than $\min(\rho/2,L)$, with endpoints $s_1\lt s_2$. If $\widehat\sigma|_ J$ were not minimizing, replace it by a minimizing geodesic segment between its endpoints. The new loop differs from the old one by less than $\rho$ at corresponding parameters (both arcs are within $\rho/2$ of $\widehat\sigma(s_1)$), so it is freely homotopic to it, i.e. in $\mathcal C$, and it is shorter than $L$: a contradiction. So $\widehat\sigma$ is locally minimizing, hence a geodesic near every $t_0$ (Theorem 6.4). So $\widehat\sigma:\mathbb R\to M$ is a periodic nonconstant geodesic, and its restriction to a period is a closed geodesic in $\mathcal C$ of minimum length. $\blacksquare$
