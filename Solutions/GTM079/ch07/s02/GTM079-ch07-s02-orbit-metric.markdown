# §7.2 — The orbit metric d_n and its open balls

**Label:** §7.2 — The orbit metric d_n and its open balls

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s02-bowen-s-definition.tex#L4-L8)

For $n\ge1$ put $d_n(x,y)=\max_{0\le i<n}d(T^ix,T^iy)$. Nonnegativity and symmetry follow from those of $d$. The term $i=0$ gives $d_n(x,y)\ge d(x,y)$, proving separation. Applying the triangle inequality at each time and taking the maximum gives $d_n(x,z)\le d_n(x,y)+d_n(y,z)$.

For $r>0$, $d_n(x,y)<r$ holds exactly when $T^iy\in B_d(T^ix;r)$ for all $0\le i<n$. Thus $B_{d_n}(x;r)=\bigcap_{i=0}^{n-1}T^{-i}B_d(T^ix;r)$. This is open in the original topology by continuity of the finitely many iterates. Conversely $d\le d_n$ puts a $d_n$-ball about each point inside the corresponding $d$-ball. The topologies coincide. In fact uniform continuity of the finitely many iterates gives uniform equivalence for each fixed $n$. Replacing the strict inequalities by weak ones gives the analogous closed-ball formula.
