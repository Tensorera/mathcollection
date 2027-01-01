# Corollary 4.2.1

**Label:** Corollary 4.2.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-remarks.tex#L72-L74) · [Finite-weight inequality](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-remarks.tex#L36-L42)

Put $p_i=m(A_i)$ and use the convex function $\phi(t)=t\log t$, extended by $\phi(0)=0$. With equal weights $1/k$, Jensen's inequality gives

```math
-\frac{\log k}{k}=\phi\left(\frac1k\sum_i p_i\right)\le\frac1k\sum_i\phi(p_i)=-\frac{H(\xi)}k.
```

Hence $H(\xi)\le\log k$. Strict convexity and the positivity of every weight imply that equality requires all $p_i$ equal. Their sum is one, so the common value is $1/k$. Conversely substitution of this value gives equality. The argument includes zero-probability cells and $k=1$.

The malformed expression $1,k$ on line 72 denotes the fraction $1/k$, as confirmed by the equal weights in the proof and the normalization of probabilities.
