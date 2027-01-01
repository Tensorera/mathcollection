# Observation after Theorem 4.28 — two-point and countably infinite state spaces

**Label:** Observation after Theorem 4.28 — two-point and countably infinite state spaces

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L22-L24)

Take the fair binary shift, whose entropy is $\log2$. On the countably infinite alphabet $\mathbb N_0$ consider the geometric distribution $p_j=(1-r)r^j$ with $0<r<1$. Every state has positive probability and the probabilities sum to one. Its entropy is

```math
H(r)=-\log(1-r)-\frac{r}{1-r}\log r,
```

because $\sum_jjp_j=r/(1-r)$. This function is continuous on $(0,1)$, tends to zero as $r\downarrow0$, and has value $2\log2$ at $r=1/2$. The intermediate value theorem gives some $r\in(0,1/2)$ with $H(r)=\log2$.

The two-sided shift with this countable state law has entropy $H(r)$ by the countable finite-entropy coordinate generator formula. Both state spaces are Lebesgue spaces. Theorem 4.28 therefore makes it conjugate and isomorphic modulo zero to the fair binary shift, although their state probability spaces have different numbers of positive-mass atoms.
