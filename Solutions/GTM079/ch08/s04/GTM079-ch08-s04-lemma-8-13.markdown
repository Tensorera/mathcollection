# Lemma 8.13

**Label:** Lemma 8.13

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-entropy-of-affine-transformations.tex#L164-L224)

The corrupted limits in the display mean $\lim_{\varepsilon\downarrow0}\limsup_{n\to\infty}$. Let $D_n(r)=\{z:\max_{0\leq j<n}\|A^jz\|<r\}$ and $b_n(r)=m(D_n(r))$. Each set is an open neighborhood of zero contained in the radius-$r$ ball, with finite positive volume. Linearity gives $D_n(x,r,A)=x+D_n(r)$ and $b_n(r)=r^pb_n(1)$.

For a compact $K$ of positive volume an $(n,\varepsilon)$-spanning set covers $K$ by translated $D_n(2\varepsilon)$, whence $m(K)\leq r_n(\varepsilon,K)b_n(2\varepsilon)$. Conversely, for any compact $K$, the translates of $D_n(\varepsilon/2)$ about separated points are disjoint and lie in the bounded set $K+B(0,\varepsilon/2)$. Thus

$$s_n(\varepsilon,K)b_n(\varepsilon/2)\leq m(K+B(0,\varepsilon/2)).$$

Taking logarithms and dividing by $n$ removes the fixed positive volume factors in the limit. The scaling identity makes $\limsup_n -n^{-1}\log b_n(r)$ independent of fixed $r>0$. The lower estimate on one positive-volume compact set and the upper estimate on every compact set give precisely the asserted formula. Finally any two norms in finite dimensions bound one another by positive constants. Their orbit metrics satisfy the same bounds, so changing norms merely rescales the separation parameter and leaves entropy unchanged.
