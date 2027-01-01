# Theorem 14.7 — verification

**Label:** Theorem 14.7 — verification

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Theorem 14.7](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L121)

**Status:** Solved

Let $H:[0,1]^2\to U$ be the given based homotopy. Its compact image lies in the open set $U$, so some $\delta>0$ has the property that every $\delta$-ball centered at an image point lies in $U$. When $U=\mathbb R^3$ any positive $\delta$ works. Uniform continuity gives $\eta>0$ for which domain points at distance less than $\eta$ have images at distance less than $\delta$.

Triangulate the square with mesh less than $\eta$, including all breakpoints of the two PL boundary loops as vertices on the respective horizontal sides. One can take a rectangular grid containing their parameter coordinates and further small subdivisions, splitting each rectangle diagonally. Assign each vertex its $H$-value and interpolate affinely over each triangle. The resulting map $F$ is PL. For $x$ in a triangle every vertex image lies in $B(H(x),\delta)$, and convexity of that ball puts $F(x)$ there too. Thus $F$ maps into $U$. On each boundary edge $H$ was already affine, so $F$ agrees with $H$ there. This preserves both specified loops and both constant vertical sides exactly, as required.
