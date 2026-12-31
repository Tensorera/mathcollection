# Chapter III, §1, embedded verification of the tower degree formula

**Label:** Chapter III, §1, embedded verification of the tower degree formula

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s01-finite-fields.tex#L12)

**Status:** Solved

Assume $[K:F]=m$ and $[K':K]=n$ are finite. Let $u_1,\ldots,u_m$ be an $F$-basis of $K$ and $v_1,\ldots,v_n$ a $K$-basis of $K'$. Expanding an element of $K'$ first in the $v_j$ and then expanding each coefficient in the $u_i$ shows that the $mn$ products $u_iv_j$ span $K'$ over $F$.

If $\sum_{i,j}c_{ij}u_iv_j=0$ with $c_{ij}\in F$, independence of the $v_j$ over $K$ gives $\sum_i c_{ij}u_i=0$ for each $j$. Independence of the $u_i$ then forces every $c_{ij}=0$. Thus $[K':F]=mn$.

In particular a finite extension of degree $m$ is algebraic, since $1,x,\ldots,x^m$ are linearly dependent for every element $x$ of that extension. The finiteness assertion about $K'/F$ uses the preceding finite-dimensional hypothesis on $K/F$.
