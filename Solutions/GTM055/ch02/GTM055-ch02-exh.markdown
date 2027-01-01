# Chapter 2 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L72-L90)

**Status:** Solved

**(i)** Write $Tx_j=\sum_i b_{ij}y_i$. Then $T(\sum_j\alpha_jx_j)=\sum_i(\sum_j b_{ij}\alpha_j)y_i$. Uniqueness of coordinates gives the column identity $\beta=B\alpha$.

**(ii)** Since $Sy_k=\sum_i a_{ik}z_i$, we have $STx_j=\sum_i(\sum_k a_{ik}b_{kj})z_i$. The coefficient of $z_i$ is exactly $(AB)_{ij}$, proving the composition rule.

**(iii)** For a matrix $A$, the map $T_A(x)=Ax$ is linear by the row sums, and $T_{aA+bB}=aT_A+bT_B$. Its values on the standard basis are exactly the columns of $A$, so the map from matrices to operators is injective. Every linear operator is determined by its values on the standard basis, and putting those values into columns supplies its matrix and proves surjectivity.

For arbitrary ordered bases let $c_X$ and $c_Y$ be the corresponding coordinate isomorphisms. The matrix of $T$ is the standard matrix of $c_YTc_X^{-1}$. The inverse correspondence sends $A$ to $c_Y^{-1}T_Ac_X$. These are mutually inverse linear maps. In natural coordinates the coordinate isomorphisms are identities, giving the final assertion. Composition also proves associativity of square matrix multiplication, and distributivity and scalar compatibility follow from the row sums.
