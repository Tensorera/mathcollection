# Lemma 9.3

**Label:** Lemma 9.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-remarks.tex#L8-L22)

Write $\alpha^n=\bigvee_{j=0}^{n-1}T^{-j}\alpha$. Given finite subcovers $\beta\subset\alpha^n$ and $\gamma\subset\alpha^k$, the nonempty sets $B\cap T^{-n}C$ form a finite subcover from $\alpha^{n+k}$. On each such intersection,

$$e^{S_{n+k}f(x)}=e^{S_nf(x)}e^{S_kf(T^nx)}\leq\sup_Be^{S_nf}\sup_Ce^{S_kf}.$$

Summing over all pairs and taking the two independent infima gives $p_{n+k}\leq p_np_k$. Thus $a_n=\log p_n$ is a finite subadditive sequence, bounded below by $-n\|f\|_\infty$. Fekete's lemma gives $\lim_{n\to\infty}a_n/n=\inf_{n\geq1}a_n/n$. The converted upper limit $n\to\alpha$ means $n\to\infty$.
