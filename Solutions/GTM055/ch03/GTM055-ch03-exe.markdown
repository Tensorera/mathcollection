# Chapter 3 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L47-L61) · [Example J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L404-L415)

**Status:** Solved

For a ternary prefix $d_1,\ldots,d_n$ put $s=\sum_{j=1}^n d_j3^{-j}$. The possible tails range over $[0,3^{-n}]$ because multiplying the tail by $3^n$ gives an arbitrary number of $[0,1]$ in ternary. Thus the numbers admitting this prefix form $[s,s+3^{-n}]$.

At level one the prefixes $0$ and $2$ give $[0,1/3]$ and $[2/3,1]$. Their union is $F_1$, including the endpoints via the appropriate choices of expansion. Within any prefix interval, appending $0$ or $2$ retains its left or right closed third. Inductively $F_n$ is exactly the union of the intervals for prefixes in $\{0,2\}^n$.

A one-free expansion belongs to every $F_n$, hence to the Cantor set. Conversely a point of the Cantor set lies in a unique retained interval at each stage because distinct intervals at the same stage are disjoint. These intervals are nested, so their prefixes are consistent. Their lengths tend to zero, forcing the point to equal the infinite series with those digits. This also handles triadic fractions without requiring both expansions to be one-free.
