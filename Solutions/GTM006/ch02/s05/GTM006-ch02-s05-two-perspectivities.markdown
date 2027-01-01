# Unnumbered exercise, Chapter II §5, line 135

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s05-the-line-in-the-plane.tex#L135)

**Status:** Solved

Let $f:W_1\to W_2$ be the restriction of an invertible linear representative of the given projectivity, and let $I=W_1\cap W_2$. Choose a point $B$ of $W_1$ with $f(B)\ne I$, and a point $A$ of $W_1$ distinct from both $I$ and $B$. This is possible even on a three-point line. For representatives $a,b$ put $M=\langle a,f(b)\rangle$. This line meets $W_1$ at $A$ and $W_2$ at $f(B)$.

Define $g:W_1\to M$ by $a\mapsto a,b\mapsto f(b)$. Then $h=f\circ g^{-1}:M\to W_2$ fixes $f(b)$ vectorwise. Both linear isomorphisms thus fix the vector intersection of their source and target pointwise.

For any such isomorphism $j:U\to U'$ of distinct vector planes, choose $u\in U$ outside the intersection and set $d=j(u)-u$. Then $d\notin U$ and $d\notin U'$. Extend $j$ to $V=U\oplus Kd$ by fixing $d$. The extension is invertible since $U'$ and $Kd$ are complementary. It fixes the plane $(U\cap U')+Kd$ vectorwise, and every vector changes by a multiple of $d$. It therefore induces a perspectivity. Applying this construction to $g,h$ proves the required two-factor assertion.
