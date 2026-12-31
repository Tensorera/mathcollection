# Section 20 — permutation verification

**Label:** Section 20 — permutation verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch20-a-wild-2-sphere-with-a-simply-connected-complement.tex#L158)

**Status:** Solved

Use right-to-left composition and write $p=(1\ 2\ 3\ 4\ 5)$, $q=(1\ 4\ 2\ 3\ 5)$. For $x=h(c_i)$ and $y=h(c_{i-1})=h(c_{i+1})$ the relator is $yx y^{-1}x^{-1}y^{-1}xy$. The two cases, listing images in order of the inputs $1,2,3,4,5$, are

| $x$ | $y$ | $xy$ | $yx$ | $yx y^{-1}x^{-1}y^{-1}xy$ |
|---|---|---|---|---|
| $p$ | $q$ | $5,4,1,3,2$ | $3,5,2,1,4$ | $1,2,3,4,5$ |
| $q$ | $p$ | $3,5,2,1,4$ | $5,4,1,3,2$ | $1,2,3,4,5$ |

For example $pq(1)=p(4)=5$ while $qp(1)=q(2)=3$. Thus every relator is killed and adjacent images fail to commute. The induced homomorphism proves that the original group is nonabelian.

There is a sign discrepancy later in the one-sided calculation. Direct substitution of $b_i^{-1}=c_{i+1}c_ic_{i-1}^{-1}c_i^{-1}c_{i+1}^{-1}$ and $a_i=c_ic_{i-1}c_i^{-1}$ into $b_i^{-1}a_ic_i$ gives the final factor $c_{i-1}$ with positive exponent, as in the present calculation. The later occurrence with inverse final factor must be corrected to use the same permutation assignment.
