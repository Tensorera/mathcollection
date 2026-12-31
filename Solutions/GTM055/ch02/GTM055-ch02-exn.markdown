# Chapter 2 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L139-L145) · [Trace and determinant discussion](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L391)

**Status:** Solved

Write $B=P^{-1}AP$ with $P$ invertible. For square matrices $U,V$, summing $u_{ij}v_{ji}$ over both indices gives $\operatorname{tr}(UV)=\operatorname{tr}(VU)$. Hence $\operatorname{tr}B=\operatorname{tr}(APP^{-1})=\operatorname{tr}A$. Multiplicativity gives $\det B=(\det P)^{-1}\det A\det P=\det A$.

If $P$ converts coordinates in a second basis into those in a first, the matrices of the same operator in those bases satisfy $AP=PB$. They are therefore similar, giving basis-independent trace and determinant. The coordinate isomorphism identifies invertibility of $T$ with invertibility of its matrix, equivalent to nonzero determinant by the matrix determinant criterion.

The hint calls the determinant a homomorphism. It preserves multiplication, which suffices here. Under the algebra-homomorphism definition in [Problem L](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L110), it would also have to be linear, which fails for $n>1$ since $\det(2I)=2^n\ne2\det I$.
