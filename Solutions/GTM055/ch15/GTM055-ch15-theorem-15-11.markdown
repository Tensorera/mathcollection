# Chapter 15 · Theorem 15.11 (Alaoglu's Theorem).

**Label:** Theorem 15.11 (Alaoglu's Theorem).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L548-L576)

**Status:** Solved

For each $x\in E$ let $D_x=\{z\in\mathbb C:|z|\leq\|x\|\}$. Each disc is compact, including $D_0=\{0\}$, so Tychonoff's theorem makes $P=\prod_{x\in E}D_x$ compact. Evaluation defines $J:B_{E^*}\to P$ by $J(f)_x=f(x)$. It is injective, and the product coordinate topology pulled back along $J$ is exactly the weak-star topology by Proposition 15.10. Hence $J$ is a homeomorphism onto its image.

The image consists precisely of the points $z\in P$ satisfying $z_{x+y}=z_x+z_y$ and $z_{ax}=az_x$ for all $x,y\in E$ and all scalars $a$. Indeed these identities define a linear functional $x\mapsto z_x$, and the coordinate disc bounds give $|z_x|\leq\|x\|$, so its norm is at most one. Each identity is a closed condition because it involves finitely many continuous coordinate projections. Their intersection is closed in $P$ and therefore compact. Transporting compactness by $J$ proves the theorem without any completeness assumption on $E$.
