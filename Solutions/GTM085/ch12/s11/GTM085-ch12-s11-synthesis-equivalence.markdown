# 12.11.4 (spectral synthesis equivalence)

**Label:** 12.11.4 (spectral synthesis equivalence)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s11-pseudomeasures-and-their-applications.tex#L53-L99) · [Local ideal principle](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-ex01-exercises.tex#L257-L263)

Identify $\ell^1(\mathbb Z)$ with the Wiener algebra $A$ by Fourier series. Its continuous dual consists of pseudomeasures, since a bounded coefficient sequence defines an absolutely convergent pairing with every $A$ function, and conversely continuity bounds the values on the norm-one characters. Write $I(E)=\{f\in A:f|_E=0\}$ and let $J(E)$ be the $A$-closure of the smooth functions vanishing on a neighborhood of $E$.

This is an ideal. For a smooth generator $u$ of that family and $g\in A$, approximate $g$ in $A$ by polynomials, whose products with $u$ remain smooth and vanish near $E$. Continuity of multiplication and closure give the assertion. Smooth bumps supported off $E$ distinguish every point outside $E$, so $J(E)$ has common zero set exactly $E$.

For every closed ideal $I$ with zero set $E$, we have $J(E)\subset I\subset I(E)$. The second inclusion is immediate. For the first take a smooth $u$ vanishing near $E$. At $x\notin E$ choose $g\in I$ with $g(x)\ne0$. On a closed arc around $x$ where $g$ is nonzero, Exercise 11.20 gives $v\in A$ agreeing with $1/g$. Thus $ugv\in I$ agrees locally with $u$. Near $E$ use the zero function in $I$. The partition-of-unity argument of Exercise 11.19 now gives $u\in I$, and closedness gives the inclusion.

By definition of support, $J(E)^\perp$ consists exactly of the pseudomeasures supported in $E$, since a smooth function on the compact circle has support disjoint from $E$ precisely when it vanishes on a neighborhood of $E$. The synthesis assertion is therefore $J(E)^\perp\subset I(E)^\perp$. The reverse inclusion always holds. Hahn–Banach separation for closed subspaces gives equality of the annihilators exactly when $J(E)=I(E)$. By the inclusions proved above this is equivalent to every closed ideal with zero set $E$ being $I(E)$, taking $I=J(E)$ for the converse.

The condition printed as $f(E)\leqslant\{0\}$ in (12.11.5) is read as vanishing on $E$, consistent with the ideal formulation. The equivalent assertion $fS=0$ follows by applying synthesis to $fg$ for every $g\in A$, and conversely by testing $fS$ on one.
