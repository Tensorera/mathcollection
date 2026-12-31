# GTM027 · Chapter 5 · T

- **Statement:** [ch05-ex01-problems.tex, T](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch05-ex01-problems.tex)
- **Status:** Solved

(a) Chain reachability is an equivalence relation by reversal and concatenation. Each class contains the radius $e$ ball at every member. Unions of classes and their complements are open.

(b) For nonempty connected $A$, suppose the compact intersection splits into closed nonempty $B,D$, with $A\subseteq B$. Their distance is $3r>0$ by 5.B. By 5.F(a) some $C_e(A)$ lies in the union of their open $r$-neighborhoods by nesting, and decrease $e$ to at most $r$. No step crosses between these neighborhoods by the triangle inequality. All intermediate points are reachable, contradicting reachability of $D$. Empty $A$ is immediate. The singleton case contains its entire component by (a) and is connected, giving equality.

(c) Each clopen reachability set contains the closure and all components meeting it. Conversely for $x\in C(A)$ each $C_e(\{x\})$ meets $A$ by reversal. Intersect these nested closed sets with $\overline A$ and use compactness to find a point of $\overline A$ in the component of $x$.

(d) By (b) and 5.F(a) every open neighborhood of a component contains a clopen chain class containing it. Such classes are saturated by connectedness.

(e) This requires proper $U$, since $U=X$ has empty complement. If the component $K$ at $x$ has closure inside $U$, it is closed there and hence compact. Choose closed $V$ with $K\subseteq V^\circ\subseteq V\subseteq U$ by normality. The component in $V$ at $x$ equals $K$ by inclusion both ways. Apply (d) in compact $V$ to find a relative clopen chain class containing $K$ inside $V^\circ$. It is clopen in $X$, nonempty and proper, a contradiction.

(f) Require at least two nonempty pieces, since a one-piece partition always exists. Start with the given compact connected set $K$ meeting multiple pieces. At each stage avoid the next piece $A_n$. If already avoided keep $K$. Otherwise choose $p\in K\cap A_j$ for $j\ne n$. By positive distance between these compact traces choose a relative open neighborhood $W$ of $K\cap A_n$ whose closure misses $K\cap A_j$. In $K\setminus\overline W$ the component at $p$ has closure meeting $\overline W$ by the proof of (e) for the specified point. Its closure misses $W$, hence avoids $A_n$, and meets multiple pieces. Replace $K$ by this compact connected closure. Nested compactness now yields a point avoiding every piece, impossible.

(g) The level set is closed in the plane, hence locally compact. Its four quadrant branches are connected graphs so each admits chains by (a). Adjacent branches approach arbitrarily closely by taking a common large coordinate in magnitude and opposite reciprocal coordinates. This joins all four by chains, though the sign of the first coordinate separates the space.
