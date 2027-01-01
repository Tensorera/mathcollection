# Proposition 1.11

**Label:** Proposition 1.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s01-hermitian-differential-geometry.tex#L443) · [Gluing](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s01-hermitian-differential-geometry.tex#L458)

Smooth Gram–Schmidt applied to local frames gives unitary frames because the successive squared norms are smooth and strictly positive. In each such frame define $D_i$ by differentiating coefficient columns. Its connection matrix is zero, hence it is metric compatible. In another unitary frame its matrix is $g^{-1}dg$, which is skew-Hermitian by differentiating $g^*g=I$.

Choose a smooth locally finite subordinate real partition of unity $\varphi_i$ and put $D=\sum_i\varphi_iD_i$, extending each weighted term by zero. The support condition and local finiteness give a smooth operator. For a function $a$, $D(a\xi)=\sum_i\varphi_i(da\otimes\xi+aD_i\xi)=da\otimes\xi+aD\xi$. Thus it is a connection. Since the weights are real, the sum of the two metric pairings with $D$ equals $\sum_i\varphi_i d\langle\xi,\eta\rangle=d\langle\xi,\eta\rangle$. This establishes compatibility.
