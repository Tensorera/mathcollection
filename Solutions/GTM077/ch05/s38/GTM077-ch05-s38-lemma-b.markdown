# §38 Relative Norms of Numbers and Ideals, Relative Differents and Relative Discriminants

**Label:** §38, Lemma (b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch05-s38-relative-norms-of-numbers-and-ideals-relative-differents-and-relative.tex#L248-L252)

Write $B=b(\theta)$ with $b\in\mathcal O_k[X]$ of degree less than $m=[K:k]$. This is possible by reduction modulo the monic minimal polynomial $\Phi$. Let $\theta_1,\ldots,\theta_m$ be its distinct roots. Lagrange interpolation gives $b(X)=\sum_i b(\theta_i)\Phi(X)/((X-\theta_i)\Phi'(\theta_i))$, since both sides have degree less than $m$ and agree at all $m$ roots.

Each $\Phi(X)/(X-\theta_i)$ is monic of degree $m-1$. Comparing coefficients of $X^{m-1}$ therefore yields $\operatorname{Tr}_{K/k}(B/\Phi'(\theta))=\sum_i b(\theta_i)/\Phi'(\theta_i)=[X^{m-1}]b(X)\in\mathcal O_k$. This includes the case $m=1$.
