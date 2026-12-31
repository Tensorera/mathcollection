# Proposition 6.7 (iii)

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch06-s07-wronski-forms.tex#L26) · [Chapter hypotheses](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch06-s01-riemann-roch-theorem.tex#L4)

**Label:** Proposition 6.7 (iii)

**Status:** Solved

Replace the coordinate by $t=z-z(p)$ and work in the completed local ring $k[[t]]$. Write $\varphi_j=c_jt^{a_j}+O(t^{a_j+1})$ with $c_j\ne0$. For derivative row $r=0,\ldots,l-1$, its entry in column $j$ is $t^{a_j-r}(c_j(a_j)_r+O(t))$, where $(a)_r=a(a-1)\cdots(a-r+1)$ and $(a)_0=1$. This formula also holds when $r>a_j$, since the corresponding leading coefficient vanishes.

Factoring $t^{a_j}$ from each column and $t^{-r}$ from each row in the Laurent-series field shows that the determinant has candidate order $\sum_j a_j-l(l-1)/2$. The remaining constant determinant is $(\prod_j c_j)\det((a_j)_r)$. The falling factorials are monic of degrees $r$, so triangular row operations turn this into $(\prod_j c_j)\prod_{i<j}(a_j-a_i)$. It is nonzero because the orders are distinct and the characteristic is zero. The tensor power of $dt$ is a local frame, so the form has precisely order $\sum_{j=1}^l(a_j-(j-1))$.
