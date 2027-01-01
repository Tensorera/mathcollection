# I. Physical statistics. — The Planck-Bose-Allard method.

**Label:** I. Physical statistics. — The Planck-Bose-Allard method.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-complements-and-details.tex#L70)

**Status:** Solved

At level $k$ partition the $g_k$ distinct states into occupancy classes of sizes $g_{km}$, giving the multinomial coefficient $g_k!/\prod_m g_{km}!$. Let $D$ be the allowed nonnegative occupancies and $Z(a)=\sum_{m\in D}a^m$. In the leading Stirling approximation maximize $-\sum_{k,m}g_{km}\log g_{km}$ up to constant terms. The normalization multipliers for each level and the global particle and energy multipliers give $\log g_{km}=b_k-m(\lambda+\mu e_k)$. Hence, with $a_k=e^{-(\lambda+\mu e_k)}$,

```math
g_{km}=g_k a_k^m/Z(a_k),\qquad n_k=g_k a_k Z'(a_k)/Z(a_k).
```

Determine the multipliers by $\sum n_k=N$ and $\sum e_kn_k=E$, omitting the former and setting $\lambda=0$ for photons. Concavity proves maximality whenever the displayed law is feasible and the sums converge. Indeed the entropy loss from this law is the sum of $g_k$ times the relative entropies of the competing level distributions against it, nonnegative by $\log t\le t-1$.

For unrestricted occupancy $Z(a)=1/(1-a)$ with $a<1$, and for $D=\{0,1\}$ it is $1+a$. Thus $Z(a)=(1+ca)^{1/c}$ for $c=-1,+1$ respectively, giving line 84 and $n_k=g_ka_k/(1+ca_k)$. Intermediate statistics use the same normalized sum over $D$.

The single-state generating function is $Z(a_ku)/Z(a_k)$. Line 90 raises this to $g_k$, so it describes the level total for independent states in the corresponding product model. Line 87 calls it a single-state function, which is incorrect for $g_k>1$. Exact fixed totals also need not give independent states.
