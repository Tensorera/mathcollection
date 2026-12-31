# Chapter V, §3, exercise to the reader on incident subspaces

**Label:** Chapter V, §3, exercise to the reader on incident subspaces

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch03-non-degenerate-forms.tex#L41)

**Status:** Solved

Let $V,W$ be finite-dimensional spaces in nondegenerate duality via $g$. Their common dimension is $n$. Define $j(S)=\{y\in W:g(x,y)=0\text{ for all }x\in S\}$ and define $j(T)$ in $V$ similarly for $T\subseteq W$. Bilinearity makes these right and left subspaces respectively.

Choose a basis $e_1,\ldots,e_n$ of $V$ whose first $r$ vectors span $S$, and its complementary basis $f_1,\ldots,f_n$ of $W$. Since $g(e_i,\sum_j f_jb_j)=b_i$, the space $j(S)$ has basis $f_{r+1},\ldots,f_n$. Thus $\dim j(S)=n-r$. Choosing a basis adapted to a subspace of $W$ proves $\dim j(T)=n-\dim T$ in the opposite direction.

The defining equations imply $S\subseteq j(j(S))$ and $T\subseteq j(j(T))$. The dimension formulas make both inclusions equalities. Also $S_1\subseteq S_2$ implies $j(S_2)\subseteq j(S_1)$, and the analogous implication holds on $W$. Hence the two assignments are mutually inverse order-reversing bijections.

Finally, vanishing on a sum is equivalent to vanishing on each summand, so $j(S_1+S_2)=j(S_1)\cap j(S_2)$. Applying the corresponding formula on $W$ and using double incidence gives $j(S_1\cap S_2)=j(S_1)+j(S_2)$. These identities establish the claimed lattice duality.
