# Definition of the quotient topology, verification and properties (a)–(b)

**Label:** Definition of the quotient topology, verification and properties (a)–(b)

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch09-s01-definitions-and-basic-properties.tex#L8)

**Status:** Solved

Put $\mathcal T=\{U\subseteq Y:f^{-1}(U)\text{ is open in }X\}$. The inverse images of $\varnothing$ and $Y$ are $\varnothing$ and $X$. Inverse images preserve arbitrary unions and finite intersections, so closure of the open sets of $X$ under these operations gives the corresponding closure of $\mathcal T$. This proves the topology axioms.

(a) The definition makes $f$ continuous. If another topology makes $f$ continuous, every one of its open sets has open inverse image, hence belongs to $\mathcal T$. Thus $\mathcal T$ is the largest such topology.

(b) A subset $A$ is closed precisely when $Y-A$ is open. Its inverse image is $X-f^{-1}(A)$, open precisely when $f^{-1}(A)$ is closed. This proves the assertion in both directions.
