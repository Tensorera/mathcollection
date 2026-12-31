# Lemma 26.37. — Adjoining finitely many bounded functions

**Label:** Lemma 26.37.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L1051)

**Status:** Solved

Write $\kappa=\mathfrak n^\partial$ and $m=\mathfrak m\ge\kappa$. Take a filter base $\mathcal B$ of size at most $m$ by closing the generators under finite intersections. Suppose no deletion of at most $m$ functions suffices. Recursively choose $m^+$ failing tests, each using fresh members of $F$ disjoint from all earlier supports. This is possible since each support has size below $\kappa$, and at stage $\beta<m^+$ the previous union has size at most $m$. Each failing test is disjoint from a base member. Thin to $m^+$ tests with a common such member $Y$ and the same finite ordered list of functions from $G$ in the agreement part. There are at most $m$ choices for these data.

Let $V$ be the set of possible simultaneous values of this finite list. It has size below $\kappa$ since each function is bounded below $\kappa$ and the product is finite. Assign a distinct thinned test to each $v\in V$. For its fresh agreement functions prescribe the constant values in $v$, and retain its original constant prescriptions. To ensure the combined support is below $\kappa$, first thin the $m^+$ tests also to a common constant-list length $\rho<\kappa$, possible since $\kappa\le m$. Then the union has size at most $|V|\cdot(|\rho|+k)$ for fixed finite agreement length $k$, hence below $\kappa$. Disjoint supports prevent conflicts.

Original consistency supplies a point of $Y$ obeying all these constant prescriptions. At that point the list from $G$ takes some value $v$. The test assigned to $v$ now holds there, contradicting its disjointness from $Y$. Therefore a deletion of size at most $m$ suffices.
