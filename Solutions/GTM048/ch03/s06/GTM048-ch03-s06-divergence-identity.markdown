# Section 3.6.2, divergence identity for skew tensors

**Label:** Section 3.6.2, divergence identity for skew tensors

[Identity and definitions](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s06-ss02-divergence.tex#L3) · [General computation replaced by an example](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s06-ss02-divergence.tex#L28)

**Status:** Solved

We supply the general calculation behind the displayed degree-two example. Fix oriented normal coordinates at the point in question, with dual bases $e_i,dx^i$. Write $C$ as a sum of terms $f e_{i_1}\wedge\cdots\wedge e_{i_p}$ with distinct increasing indices. It suffices to treat one term. Permuting the basis with the corresponding orientation sign reduces it to $C=f e_1\wedge\cdots\wedge e_p$.

Write $\beta=dx^{p+1}\wedge\cdots\wedge dx^4$ and $\Omega=dx^1\wedge\cdots\wedge dx^4$ at the chosen point. With the normalized products in the text, the contraction formula yields $i(C)\Omega=f\beta/p!$. The coordinate volume coefficient has zero first derivatives there by metric compatibility and normality. Hence

$d(i(C)\Omega)=\frac1{p!}\sum_{a=1}^p(\partial_af)dx^a\wedge\beta$.

On the other hand, contraction of the last contravariant slot of the normalized alternating product gives

$\operatorname{div}C=\frac1p\sum_{a=1}^p(-1)^{p-a}(\partial_af)e_1\wedge\cdots\wedge\widehat e_a\wedge\cdots\wedge e_p$.

Contracting each remaining $(p-1)$-vector into the volume gives $(-1)^{p-a}dx^a\wedge\beta/(p-1)!$. The signs cancel and the preceding expressions coincide. This includes $p=1$ and $p=4$ with empty products interpreted as scalars. In higher degree $C=0$. Tensoriality now proves the identity everywhere.
