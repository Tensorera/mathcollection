# Theorem 18.1 — verification

**Label:** Theorem 18.1 — verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s18-the-antoine-set.tex#L67)

**Status:** Solved

Write $T=T_1$ and $X=T-\bigcup_i(C_i\cup D_i)$. The cyclic chain in the construction provides a closed curve $J$ in the removed set running once longitudinally around $T$. To construct it, choose a point in each successive intersection of a spanning disk $D_i$ with the neighboring solid torus $C_{i+1}$. Join it within $C_{i+1}$ to the boundary of $D_{i+1}$ and continue across that disk to the next chosen point. Use short paths in the successive sectors of the circular chain. Their projection around the axis makes one circuit, as in Figure 18.1. Small choices in the interiors give a simple curve, although only a cycle is needed.

Identify $\partial T$ by longitude and meridian coordinates with $S^1\times S^1$. The longitude coordinate extends over $T$ by projection to its core. A meridian of $T$ links $J$ once, so the linking-number homomorphism on $H_1(\mathbb R^3-J;\mathbb Z)$ gives a circle-valued map on $X$ of degree one on a meridian. Here one may use $[X,S^1]=H^1(X;\mathbb Z)$, or take the angular map dual to an oriented spanning surface of $J$. Reverse its sign if needed. Subtracting an integral multiple of the longitude coordinate makes its degree zero on the chosen longitude.

The resulting pair of coordinates restricts on $\partial T$ to a map inducing the identity on both generators of $H_1(\partial T)$. It is homotopic there to the identity, by lifting the coordinatewise quotient with the identity to $\mathbb R^2$. The removed compact set is inside $\operatorname{Int}T$, so an entire collar of $\partial T$ is available in $X$. Insert this homotopy on the collar, taking the identity at the outer edge and the constructed map at the inner edge. This produces a retraction onto $\partial T$.
