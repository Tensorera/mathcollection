# 21.1.5. Theorem (Kolchin–Mal'cev). (iii)

**Label:** 21.1.5. Theorem (Kolchin–Mal'cev). (iii)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s21-ss01-almost-triangularizability.tex#L94)

**Status:** Solved

For each factor $V_i/V_{i+1}$ let $G_i$ be the inverse image of the abelian normal subgroup in its irreducible image given by (ii). The common kernel of the maps $G\to G/G_i$ is $G_0$, so $[G:G_0]\le\prod_i[G:G_i]\le\rho(n)^n$ for a nondecreasing bound $\rho$.

The assertion at line 100 that $G_0$ is abelian is generally false. For instance the full unitriangular group of degree three acts trivially on all standard one-dimensional factors and is nonabelian. What holds is that $G_0$ acts through an abelian group on each factor. Commuting matrices over an algebraically closed field have a common eigenline, and induction on the quotient supplies a full invariant flag in that factor. Pulling the flags back and concatenating them yields the desired flag on $V$. Choosing $f_j\in\hat V_j\setminus\hat V_{j+1}$ gives $f_jg\in\langle f_j,\ldots,f_n\rangle$ for every $g\in G_0$. The resulting row-action matrices are upper triangular.
