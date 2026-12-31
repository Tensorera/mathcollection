# Definition 2.3. Oriented boundaries for n = 1, 2, 3

**Label:** Definition 2.3. Oriented boundaries for n = 1, 2, 3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch02-s02-definition-of-cubical-singular-homology-groups.tex#L49-L80)

With $A_i$ fixing coordinate $i$ at zero and $B_i$ fixing it at one, the three formulas are

```math
\begin{aligned}
\partial_1T&=T(1)-T(0),\\
\partial_2T&=B_1T-A_1T+A_2T-B_2T,\\
\partial_3T&=B_1T-A_1T+A_2T-B_2T+B_3T-A_3T.
\end{aligned}
```

The interval points from its negative to its positive endpoint. The square has the following positive traversal.

```text
(0,1) <----- (1,1)
  |            ^
  v            |
(0,0) -----> (1,0)
```

For the cube the ordered face coordinates are $(y,z),(x,z),(x,y)$ respectively. Their cross products point along $+x,-y,+z$, explaining the signs on the faces at one and the reversed signs at zero. Equivalently the outward normal followed by the signed face basis gives the ambient orientation. Applying $T$ parametrizes these faces even if the image overlaps itself.
