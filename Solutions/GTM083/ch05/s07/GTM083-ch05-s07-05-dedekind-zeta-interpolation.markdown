# 5.5

**Label:** 5.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L39)

## Solution

The hypotheses imply $\omega^n=1$, including at $p=2$ because $n$ is even. Thus interpolation gives $L_p(1-n,\chi)=(1-\chi(p)p^{n-1})L(1-n,\chi)$ for every $\chi\in X$. Multiply and use the abelian factorization $\zeta_K(s)=\prod_{\chi\in X}L(s,\chi)$ to get

$$\zeta_{K,p}(1-n)=\zeta_K(1-n)\prod_{\chi\in X}(1-\chi(p)p^{n-1}).$$

If $K$ is complex then complex conjugation acts nontrivially, and some character of its abelian Galois group takes value $-1$ there. For such an odd character every interpolated Bernoulli number vanishes by parity. Analyticity and the accumulation of interpolation arguments imply $L_p(s,\chi)\equiv0$. Hence the entire product is identically zero as a meromorphic function, with any apparent singularity removable.
