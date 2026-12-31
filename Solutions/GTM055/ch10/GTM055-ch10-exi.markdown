# Chapter 10 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L55-L61)

**Status:** Solved

The inequality $|\int f\,d\xi|\le\int|f|\,d|\xi|\le|\xi|(X)$ gives the upper bound. For the reverse fix a finite Borel partition $E_1,\ldots,E_m$ and choose $c_j=\overline{\xi(E_j)}/|\xi(E_j)|$ when the mass is nonzero, and zero otherwise. Then $s=\sum_jc_j\chi_{E_j}$ has modulus at most one and integral $\sum_j|\xi(E_j)|$.

By inner regularity choose disjoint compact $K_j\subset E_j$ with $\sum_j|\xi|(E_j\setminus K_j)<\varepsilon$. Normality of the compact Hausdorff space gives pairwise disjoint open neighborhoods $U_j$ of the nonempty $K_j$, by separating each pair and intersecting the corresponding finitely many neighborhoods. Choose continuous $0\le h_j\le1$ equal to one on $K_j$ and zero off $U_j$ by Urysohn's lemma, taking zero for empty $K_j$. Then $f=\sum_jc_jh_j$ is continuous with $|f|\le1$ and agrees with $s$ on the union of the compact sets. Hence $|\int(f-s)\,d\xi|<2\varepsilon$. The proposed supremum is at least $\sum_j|\xi(E_j)|-2\varepsilon$. Let $\varepsilon$ tend to zero and take the supremum over partitions.
