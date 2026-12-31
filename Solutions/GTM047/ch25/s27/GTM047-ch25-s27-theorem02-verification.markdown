# Theorem 27.2 — two cellular moves verification

**Label:** Theorem 27.2 — two cellular moves verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch25-s27-the-dehn-lemma.tex#L31)

**Status:** Solved

Use coordinates $A=(\mathbb R/\mathbb Z)\times[0,1]$ with $J'$ at height $1/2$. Compactness puts $J$ below a height $b<1$. Choose two proper closed arcs $I_1,I_2$ of the angular circle with smaller closed arcs $K_i\subset\operatorname{Int} I_i$ covering the circle. Let $0<a<1/2$ and choose $b>1/2$ as well.

For each $i$ construct a homeomorphism supported on the rectangular disk $I_i\times[0,1]$ preserving each vertical fiber. On each vertical line through an endpoint of $I_i$ take the identity. On vertical lines through the endpoints of $K_i$ use the increasing piecewise linear map fixing $0,1$ and carrying $b$ to $a$. Subdivide the angular interval at the endpoints of $K_i$ and the vertical interval at $b$. Triangulate the resulting rectangles and map each triangle affinely to the one with the specified vertex images. The image subdivision consists of quadrilaterals between the bottom, the new middle graph and the top, with the corresponding diagonals. Thus the result is a PL homeomorphism. It fixes the disk boundary, never increases height and takes every point of height at most $b$ above $K_i$ to height at most $a$.

Compose the two maps. Each original point of $J$ has angular coordinate in at least one $K_i$. The first map never raises it and neither changes its angular coordinate. After both moves its height is at most $a<1/2$. Both maps are cellular and fix the annulus boundary, proving the stated bound of two moves.
