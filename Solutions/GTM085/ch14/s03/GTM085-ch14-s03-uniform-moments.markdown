# 14.3.4(2)

**Label:** 14.3.4(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch14-s03-applications-to-fourier-series.tex#L114-L118)

Write $F=\|f\|_2$ and suppose $F>0$. For finite signed Fourier sums, the even-moment pairing estimate at each $x$ gives $\mathbb E_\omega|\sum_{|n|\leq N}\rho_n(\omega)\widehat f(n)e^{inx}|^{2k}\leq(2k-1)!!F^{2k}$. Integrate over normalized circle measure and pass to the $L^2$ limit on the product space along an almost everywhere convergent subsequence. Fatou gives $\mathbb E\|f_\omega\|_{2k}^{2k}\leq(2k-1)!!F^{2k}\leq(2k)^kF^{2k}$.

For $\alpha\geq4$ remove the union of the events $\|f_\omega\|_{2k}>\alpha\sqrt{k}F$ for $k\geq1$. Markov bounds its measure by $\sum_{k\geq1}(2/\alpha^2)^k=2/(\alpha^2-2)<4/\alpha$. For $1\leq p<\infty$ choose $k=\lceil p/2\rceil$, so $k\leq p\leq2k$. Outside the union, monotonicity gives $\|f_\omega\|_p\leq\alpha\sqrt pF$. For $0<\alpha<4$ take the entire group as exceptional, and for $F=0$ take the empty set. Thus $B=4$ works.
