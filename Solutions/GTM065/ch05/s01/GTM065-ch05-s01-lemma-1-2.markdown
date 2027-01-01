# Lemma 1.2

**Label:** Lemma 1.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s01-hermitian-exterior-algebra-on-a-hermitian-vector-space.tex#L254)

Write $t_j=x_j\wedge y_j$, $w_j=-2it_j$, and orient each two-plane by $t_j$. Its Hodge star satisfies $*_j1=t_j$, $*_jt_j=1$, $*_jz_j=-iz_j$ and $*_j\bar z_j=i\bar z_j$. The last two follow from $*_jx_j=y_j$ and $*_jy_j=-x_j$.

For forms $u_j$ of degree $d_j$ in the separate planes, the star of their ordered product is the ordered product of their planar stars multiplied by $(-1)^{\sum_{j<k}(2-d_j)d_k}$. Indeed this is the sign needed to move each complementary factor across the later input factors when forming the volume. Only pairs of odd-degree factors affect the parity. For the stated monomial there are $a+b$ such factors. Reordering the single factors into plane order and back has cancelling signs, since the single factors retain their indices.

Each index in $M$ contributes $-2i$ under the planar star, while each unused index contributes $t_j=w_j/(-2i)$. Thus the coefficient of $z_A\wedge\bar z_B\wedge w_{M'}$ is $(-1)^{(a+b)(a+b-1)/2}(-i)^ai^b(-2i)^{m-|M'|}$. Put $p=a+b+2m$. Then $m-|M'|=p-n$, and $(-i)^ai^b=(-1)^{a+b}i^{a-b}$. Since $p(p+1)/2+m$ differs from $(a+b)(a+b+1)/2$ by an even integer, this coefficient is exactly $i^{a-b}(-1)^{p(p+1)/2+m}(-2i)^{p-n}$. It is nonzero, proving the full formula including nonempty $B$.
