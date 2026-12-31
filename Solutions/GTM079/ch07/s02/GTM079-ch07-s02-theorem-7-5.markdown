# Theorem 7.5

**Label:** Theorem 7.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L133-L151)

Suppose $K\subset\bigcup_{i=1}^mK_i$ with all sets compact. Empty covering sets can be discarded. The union of minimum $(n,\varepsilon)$-spanning sets for the $K_i$ spans $K$. Hence

$r_n(\varepsilon,K)\le\sum_{i=1}^m r_n(\varepsilon,K_i)\le m\max_i r_n(\varepsilon,K_i)$.

Taking normalized logarithms and upper limits eliminates $\log m/n$. For finitely many sequences the upper limit of their pointwise maximum equals the maximum of their upper limits, since a maximizing index can be held fixed along an infinite subsequence. Thus $r(\varepsilon,K,T)\le\max_i r(\varepsilon,K_i,T)\le\max_i h(T;K_i)$. Letting $\varepsilon\downarrow0$ proves the assertion, including infinite values.

If $K=\bigcup_iK_i$, monotonicity in the compact set supplies the reverse inequality and gives equality.
