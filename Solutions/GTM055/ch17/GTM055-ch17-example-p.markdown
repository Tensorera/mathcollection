# Chapter 17 · Example P.

**Label:** Example P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1199-L1205)

**Status:** Solved

Compactness of $\sigma(x)$ ensures that its largest modulus is attained. Thus $\sigma(x)\subset D_R$ precisely when $r_{\mathcal A}(x)<R$. Suppose this holds and $f(z)=\sum_{n\ge0}\alpha_nz^n$ on $D_R$. Its Taylor polynomials converge uniformly on compact subsets. Theorem 17.25 and polynomial evaluation give

$$f(x)=\lim_N\sum_{n=0}^N\alpha_nx^n.$$

For absolute convergence choose $r_{\mathcal A}(x)<s<t<R$. The spectral radius formula gives $\|x^n\|\le s^n$ for all sufficiently large $n$. Cauchy's coefficient estimate gives $|\alpha_n|\le M_tt^{-n}$ with $M_t=\max_{|z|=t}|f(z)|$. The tail of $\sum_n|\alpha_n|\|x^n\|$ is bounded by a convergent geometric series with ratio $s/t$. This also covers functions with infinite Taylor radius by choosing finite $s,t$.
