# GTM154 · Chapter 7 · Example R

- **Statement:** [Example R, higher-dimensional Peano curves](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s07-continuity-and-limits.tex)
- **Status:** Solved

For $n\ge1$ use the Cantor expansion $t=\sum_{k\ge1}2b_k3^{-k}$ with bits $b_k$. These digits are unique since a first difference at $k$ separates points by at least $3^{-k}$ after allowing for the tail. Set

```math
F_j(t)=\sum_{r=0}^\infty b_{j+rn}2^{-r-1},\qquad 1\le j\le n.
```

Interleaving binary expansions of prescribed coordinates (using all ones for one) gives a preimage of every point of the unit cube. Agreement on the first $nm$ bits bounds Euclidean displacement by $\sqrt n\,2^{-m}$, proving continuity by the separation estimate. Interpolate linearly across every complementary gap. Problem 7J applies to the Euclidean normed target, giving a continuous curve on the interval. The cube is convex so its image remains exactly the cube, which contains the nonempty open unit box.
