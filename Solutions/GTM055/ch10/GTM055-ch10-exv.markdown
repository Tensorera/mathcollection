# Chapter 10 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L171)

**Status:** Solved

By T all continuous complex functions are Baire measurable. The class of Baire measurable functions is closed under pointwise limits, so it contains the Baire hull $H$ of the continuous functions. By U the hull is an algebra and contains constants. Thus $\mathcal D=\{E:\chi_E\in H\}$ contains the full space and is closed under complements, intersections and finite unions by the corresponding indicator formulas. Countable unions follow by taking pointwise limits of indicators of finite initial unions.

If $X$ is metrizable, for every nonempty closed $F$ the continuous functions $\max(0,1-nd(x,F))$ converge pointwise to $\chi_F$. Thus $\mathcal D$ contains all closed sets. If $X$ is sigma-compact and locally compact Hausdorff, it is regular and Lindelöf, hence normal. For clarity, disjoint closed sets admit countable open covers $U_n,V_n$ of the respective sets whose closures avoid the opposite set. The unions of $U_n\setminus\bigcup_{j\le n}\overline{V_j}$ and $V_n\setminus\bigcup_{j\le n}\overline{U_j}$ are disjoint open neighborhoods. For a closed $G_\delta$ set $F=\bigcap_n W_n$ with decreasing open $W_n$, Urysohn's lemma gives continuous $0\le h_n\le1$ equal to one on $F$ and zero off $W_n$. Then $h_n\to\chi_F$ pointwise.

In either case $\mathcal D$ contains the Baire generators, hence all Baire sets. Baire simple functions belong to $H$ by linearity and every Baire measurable complex function is a pointwise limit of such simple functions. This gives the asserted equality.
