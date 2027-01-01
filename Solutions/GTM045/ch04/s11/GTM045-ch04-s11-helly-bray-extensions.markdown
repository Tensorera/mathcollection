# *11.4 Further extension and convergence of moments. — verification of the Helly-Bray extensions

**Label:** *11.4 Further extension and convergence of moments. — verification of the Helly-Bray extensions

[Reader prompt](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch04-s11-distribution-functions.tex#L306) · [Earlier extensions](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch04-s11-distribution-functions.tex#L278)

**Status:** Solved

Write $\mu_n=dF_n$, $\mu=dF$. These are subprobabilities. Weak convergence in the book's sense gives convergence on bounded intervals whose endpoints are $\mu$-continuity points. For continuous $g$ vanishing at both infinities,

```math
\sup_n\int_{|x|>R}|g|\,d\mu_n\le\sup_{|x|>R}|g(x)|\longrightarrow0.
```

Thus $|g|$ is uniformly integrable in the spatial-tail sense of §11.4, and Theorem A(ii) gives the extended Helly–Bray lemma of §11.3.

For complete convergence the total masses converge as well. Apply A(iii) to the constant function one. It gives $\sup_n\mu_n(\{|x|>R\})\to0$. Equivalently, choose continuity endpoints capturing nearly all the limiting mass, pass to the limit in the mass on that interval and the total mass, then enlarge the interval for the finitely many initial measures. For bounded continuous $g$, multiplication by $\|g\|_\infty$ gives the uniform tail estimate for $|g|$, so A(ii) gives the Helly–Bray theorem. All arguments use only increments of the distribution functions and are unchanged by additive constants. Bounded continuity intervals also recover the local lemma by uniform step approximation on the interval.
