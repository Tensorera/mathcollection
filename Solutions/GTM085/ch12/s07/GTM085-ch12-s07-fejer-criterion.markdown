# 12.7.6

**Label:** 12.7.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s07-more-about-m-and-l-p.tex#L224-L274) · [Weak compactness criterion](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s03-convergence-of-distributions.tex#L202-L219)

If $c_n=\widehat f(n)$ for $f\in L^p$, the means are $\sigma_N=F_N*f$. Positivity and normalized integral one of the Fejér kernel give $\|\sigma_N\|_p\leq\|f\|_p$ by Young's inequality, including $p=\infty$.

Conversely a finite limsup gives a bounded sequence in $L^p$, since the finitely many initial polynomial norms are finite. For $1<p<\infty$, reflexivity gives a weakly convergent subsequence with limit $f\in L^p$. For $p=\infty$, the bounded ball is weak-star compact and metrizable because $L^1(T)$ is separable, so there is a weak-star convergent subsequence with limit $f\in L^\infty$. In either case one can test against each $e_{-n}$. By (12.7.6), for fixed $n$ and $N_k\geq|n|$,

```math
\widehat f(n)=\lim_k\widehat{\sigma_{N_k}}(n)=\lim_k\left(1-\frac{|n|}{N_k+1}\right)c_n=c_n.
```

This proves sufficiency for every stated exponent. The endpoint $p=1$ is excluded because bounded Fejér means may instead represent a singular measure.
