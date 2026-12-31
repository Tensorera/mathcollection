# Definition 4.9 and following Remark

**Label:** Definition 4.9 and following Remark

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L14-L24)

Write $\mathcal A_n=\bigvee_{i=0}^{n-1}T^{-i}\mathcal A$. Its atoms encode the consecutive outcomes of the experiment represented by $\mathcal A$. Thus $H(\mathcal A_n)$ measures the full information of the $n$ observations, including their dependence, and $H(\mathcal A_n)/n$ is its average per observation.

Nonnegativity of the entropy terms gives $H(\mathcal A_n)\ge0$. Subadditivity of entropy under joins and preservation under preimages give $H(\mathcal A_n)\le\sum_{i=0}^{n-1}H(T^{-i}\mathcal A)=nH(\mathcal A)$. Also $\mathcal A_{n+p}=\mathcal A_n\vee T^{-n}\mathcal A_p$, whence the sequence of block entropies is subadditive. Fekete's lemma gives convergence of the normalized sequence to its infimum. Therefore $0\le h(T,\mathcal A)\le H(\mathcal A)<\infty$. The decreasing property follows from the conditional-increment argument of Theorem 4.10.
