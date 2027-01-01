# 15.2.8 (exclusion of sums of two infinite sets)

**Label:** 15.2.8 (exclusion of sums of two infinite sets)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L275)

Suppose $F+G\subset E$ with $F,G$ infinite and $E$ Sidon of constant $B$. For arbitrary $m=2^r$ choose distinct $a_1,\ldots,a_m\in F$. Choose $b_1,\ldots,b_m\in G$ successively so that all $a_i+b_j$ are distinct. At each step the forbidden values belong to the finite union of translates $b_l+\{a_i-a_k:1\leq i,k\leq m\}$ for earlier $l$.

Let $H$ be the $m$ by $m$ Sylvester matrix with entries $\pm1$ satisfying $HH^*=mI$, obtained by starting with $(1)$ and replacing $H$ by the block matrix with rows $(H,H)$ and $(H,-H)$. Form

```math
P(x)=\sum_{i,j=1}^m H_{ij}e^{i(a_i+b_j)x}.
```

Distinctness gives $\|\widehat P\|_1=m^2$. Writing the sum as the bilinear pairing of the vectors $(e^{ia_ix})_i$ and $H(e^{ib_jx})_j$, Cauchy–Schwarz gives $|P(x)|\leq\sqrt m\sqrt m\sqrt m=m^{3/2}$. The Sidon inequality forces $\sqrt m\leq B$ for arbitrarily large powers of two, a contradiction.
