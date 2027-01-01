# Chapter IV, (2.5) and Lemma 2.6 — Dimension of the cone

**Label:** (2.5) and Lemma 2.6, dimension of the cone

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s02-dimension-of-arbitrary-varieties.tex#L174) · [Local dimension assertion](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s02-dimension-of-arbitrary-varieties.tex#L208)

**Status:** Solved

Write $C=H(V)$ for the affine cone and let the representative hyperplane be $H=\{L=1\}$ for a linear form $L$ nonzero on the chosen projective point. There is a biholomorphic isomorphism

```math
(C\cap H)\times\mathbb C^*\longrightarrow C\cap\{L\ne0\},\quad (q,t)\longmapsto tq,
```

with inverse $v\mapsto(v/L(v),L(v))$. In local manifold charts this adds exactly one complex coordinate. At a singular point the same dimension shift follows by taking the maximum of dimensions of nearby manifold germs as in Definition 2.3. More explicitly, a smooth germ of the first factor gives a smooth product germ, and a smooth product germ has a smooth level slice of its second coordinate because that coordinate has nonzero derivative in the $t$ direction. Thus $\dim_q C=1+\dim_q(C\cap H)$.

For another representative hyperplane the two representatives of $P$ differ by a nonzero scalar. Scalar multiplication is an automorphism of the cone and preserves local dimension. Subtracting one proves (2.5). Finally every irreducible component of a nonempty projective cone has nonzero points, and the nonzero part is covered by these products. Consequently $\dim C=\dim V+1$. The formula concerns nonempty projective varieties.
