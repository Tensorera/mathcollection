# Chapter 5 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L203-L239)

**Status:** Solved

The product of the two compact ranges is compact, so $g$ is uniformly continuous there. The line-integral bound gives

```math
|f_1(\zeta)-f_1(\zeta')|\le L_\beta\sup_{\lambda\in W_\beta}|g(\zeta,\lambda)-g(\zeta',\lambda)|.
```

The right side tends to zero with $|\zeta-\zeta'|$, proving continuity. Interchanging the roles proves continuity of $f_2$. With $\zeta=\alpha(s)$ and $\zeta'=\alpha(s')$ this same estimate gives the requested $L_\beta\varepsilon$ bound whenever $|s-s'|<\delta$ for the parameter rectangle's uniform-continuity modulus.

Choose partitions of both intervals of mesh below this $\delta$, with right-endpoint tags. For fixed $\zeta=\alpha(s)$, the oscillation of $t\mapsto g(\zeta,\beta(t))$ on intervals of parameter length below $\delta$ is less than $\varepsilon$, uniformly in $s$. Thus [Problem D(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L69-L77) bounds the difference between $f_1(\zeta)$ and the indicated inner right-endpoint sum by $2L_\beta\varepsilon$. Inserting these approximations into the outer right-endpoint sum costs at most $2L_\alpha L_\beta\varepsilon$, since the absolute increments of $\alpha$ sum to at most $L_\alpha$. The outer sum for $f_1$ itself differs from its integral by at most $2L_\alpha L_\beta\varepsilon$ by the preceding parameter estimate and the refinement proof of Problem D(ii). Therefore the double sum (18) differs from $\int_\alpha f_1\,d\zeta$ by at most $4L_\alpha L_\beta\varepsilon$.

Reversing the order of the finite sum gives the same bound for its difference from $\int_\beta f_2\,d\lambda$. The two integrals consequently differ by at most $8L_\alpha L_\beta\varepsilon$ for arbitrary $\varepsilon>0$, so they agree. If either length vanishes both iterated integrals vanish. The final $L_x$ at line 239 denotes $L_\alpha$ in the displayed calculation.
