# Lemma 9.5

**Label:** Lemma 9.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-remarks.tex#L122-L172)

Write $\alpha^r=\bigvee_{i=0}^{r-1}T^{-i}\alpha$ and $M=\|f\|_\infty$. For $\beta=\bigvee_{i=0}^kT^{-i}\alpha$ we have $\beta^n=\alpha^{n+k}$. On their common members the two orbit sums $S_nf$ and $S_{n+k}f$ differ by at most $kM$. Consequently, for either choice $w=p$ or $w=q$,

$$e^{-kM}w_{n+k}(T,f,\alpha)\leq w_n(T,f,\beta)\leq e^{kM}w_{n+k}(T,f,\alpha).$$

The normalized logarithms therefore have the same upper limits, since $(n+k)/n\to1$ and the rates are bounded by using any fixed finite subcover and the bound on $f$. For $p$ the limits exist by Lemma 9.3.

If $T$ is invertible, pulling a finite subcover back by $T$ gives a bijection between the subcovers for $\gamma^n$ and $(T^{-1}\gamma)^n$. The corresponding weights differ by factors between $e^{-2M}$ and $e^{2M}$, since $S_nf(T^{-1}x)-S_nf(x)=f(T^{-1}x)-f(T^{n-1}x)$. Thus shifting a cover by any fixed integer power preserves both rates. Apply this to $\bigvee_{i=-m}^kT^{-i}\alpha$, whose pullback by $T^m$ is $\alpha^{k+m+1}$. This proves the two-sided assertion as well. The inconsistent endpoint $k-1$ in the final sentence of the statement does not affect the fixed-length conclusion.
