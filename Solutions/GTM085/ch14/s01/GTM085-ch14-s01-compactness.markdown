# 14.1.1 (compactness and Hausdorff property)

**Label:** 14.1.1 (compactness and Hausdorff property)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch14-s01-harmonic-analysis-on-the-cantor-group.tex#L4-L16)

Enumerate $\mathbb Z$ as $j_1,j_2,\ldots$ and define $d(\omega,\phi)=\sum_{k\geq1}2^{-k}1_{\{\omega(j_k)\ne\phi(j_k)\}}$. This metric gives the cylinder topology. Agreement in the first $m$ coordinates bounds the distance by $2^{-m}$, while distance less than $2^{-m}$ forces agreement there. In particular the space is Hausdorff.

Given any sequence, choose an infinite subsequence constant at $j_1$, then an infinite subsequence of that one constant at $j_2$, and continue. The diagonal subsequence is eventually constant at each coordinate. The resulting limiting signs define a group element, and the metric tail estimate proves convergence to it. Sequential compactness of a metric space implies compactness, establishing the claim without Tychonoff's theorem.
