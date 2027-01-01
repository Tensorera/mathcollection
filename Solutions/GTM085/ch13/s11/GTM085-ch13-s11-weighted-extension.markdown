# 13.11.4(1) (extension to arbitrary ℓᵖ sequences)

**Label:** 13.11.4(1) (extension to arbitrary ℓᵖ sequences)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-theorems-of-hardy-and-littlewood-marcinkiewicz-and-zygmund.tex#L117-L145)

Let $1<p\leq2$ and $\phi\in\ell^p(\mathbb Z)$. The finite truncations $\phi_N=1_{[-N,N]}\phi$ converge in $\ell^p$. The estimate already proved for finite sequences applies to differences and makes $\omega\widehat\phi_N$ Cauchy in $L^p(\nu)$, where $d\nu=\omega^{-2}dm$. Let its limit be $G$.

Hausdorff–Young gives $\widehat\phi_N\to\widehat\phi$ in $L^{p'}(m)$, so a subsequence converges almost everywhere for Haar measure. A further subsequence has $\omega\widehat\phi_N\to G$ almost everywhere for $\nu$. Since the weight is positive and finite almost everywhere, the measures have the same null sets and $G=\omega\widehat\phi$ almost everywhere. Taking limits in the finite-sequence bound gives

```math
\left(\int\omega^{p-2}|\widehat\phi|^p\,dm\right)^{1/p}=\|G\|_{L^p(\nu)}\leq A_p\|\phi\|_{\ell^p}.
```

Equivalently, Fatou's lemma on the first almost-everywhere convergent subsequence already gives the inequality directly.
