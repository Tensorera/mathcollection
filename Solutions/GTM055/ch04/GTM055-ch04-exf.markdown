# Chapter 4 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L104)

**Status:** Solved

For a positive Lipschitz constant $M$ and any $\varepsilon>0$ take $\delta=\varepsilon/M$. Whenever $\rho(x,y)<\delta$, the image distance is at most $M\rho(x,y)<\varepsilon$. This choice works throughout the domain.

For $A\ne\varnothing$, the triangle inequality gives $d_A(x)\le\rho(x,y)+d_A(y)$ after taking the infimum over $A$. Reversal of the points proves $|d_A(x)-d_A(y)|\le\rho(x,y)$.

For each coordinate projection on either scalar field,

```math
|\xi_i-\eta_i|\le\left(\sum_{k=1}^n|\xi_k-\eta_k|^2\right)^{1/2}.
```

Thus the distance function and the projections all admit Lipschitz constant one.
