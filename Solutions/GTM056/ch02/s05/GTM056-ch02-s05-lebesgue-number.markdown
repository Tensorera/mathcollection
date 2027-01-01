# §5, Footnote 3, Lebesgue number lemma

**Label:** §5, Footnote 3, Lebesgue number lemma

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch03-s05-the-fundamental-group-of-a-circle-is-infinite-cyclic.tex#L46)

**Status:** Solved

Let $\mathcal U$ be an open cover of a nonempty compact metric space $X$. For each $x\in X$ choose $U_x\in\mathcal U$ containing $x$ and a radius $r_x>0$ such that $B(x,2r_x)\subseteq U_x$. Compactness gives a finite subcover $B(x_j,r_{x_j})$, $1\le j\le m$. Put $\delta=\min_j r_{x_j}>0$.

If a nonempty subset $A$ has diameter less than $\delta$, choose $a\in A$ and $j$ with $a\in B(x_j,r_{x_j})$. For every $b\in A$ the triangle inequality gives $d(b,x_j)\le d(b,a)+d(a,x_j)<\delta+r_{x_j}\le2r_{x_j}$. Thus $A\subseteq U_{x_j}$, as required. Empty subsets impose no additional restriction for a nonempty cover. For an empty space the assertion about nonempty subsets is vacuous.
