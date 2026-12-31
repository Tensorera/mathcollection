# Theorem 6.18

**Label:** Theorem 6.18

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s05-unique-ergodicity.tex#L26-L54)

An orientation-reversing circle homeomorphism has a fixed point. Indeed a lift $F$ satisfies $F(t+1)=F(t)-1$, so $F(t)-t$ takes an integer value by continuity. Thus $T$ preserves orientation. Choose an invariant probability $\nu$ by Corollary 6.9.1. It has no atoms, since the distinct points of any orbit would otherwise all have the same positive mass.

(a) Identify the circle with $\mathbb R/\mathbb Z$ using anticlockwise coordinates. Let $H(t)$ on $[0,1]$ be the $\nu$-mass of the anticlockwise arc from the origin to $t$, with endpoint values $0,1$, and extend by $H(t+1)=H(t)+1$. Absence of atoms gives continuity. The map $H$ is nondecreasing and induces a continuous surjection $\phi$ of the circle. Its fibers are points or closed arcs, since the level sets of the nondecreasing lift are intervals, with integer translates corresponding to the same circle fiber.

Let $F$ be an increasing lift of $T$. For $s<t<s+1$, preservation of arc orientation and of measure gives $H(F(t))-H(F(s))=H(t)-H(s)$. Consequently $H(F(t))-H(t)$ is a constant $\alpha$. Thus $\phi T=S\phi$ for rotation $S$ by $\alpha$ modulo one. If $q\alpha$ were an integer for some $q>0$, $T^q$ would map each fiber onto itself. A point fiber would be fixed, and a closed proper arc mapped to itself also has a fixed point by the interval fixed-point theorem. Both contradict the hypothesis. Hence $\alpha$ is irrational and $S$ is minimal.

For every invariant probability $\eta$, $\phi_*\eta$ is invariant under this irrational rotation and equals Haar probability $m$. Indeed invariance under the dense cyclic subgroup extends to all rotations by continuity of integrals, and normalized Haar measure is unique. The values having a nondegenerate fiber are at most countable, since the interiors of those arcs are disjoint and each contains a member of a countable dense set. Write $B$ for this countable set. Then $m(B)=0$ and every invariant $\eta$ gives $\phi^{-1}B$ measure zero. For closed $C\subset K$, the compact image $\phi(C)$ is Borel and $\phi^{-1}\phi(C)\setminus C\subset\phi^{-1}B$. Hence $\eta(C)=m(\phi(C))$, independently of $\eta$. Regularity gives equality on all Borel sets. This proves unique ergodicity.

(b) If $T$ is minimal, every nonempty open set has positive $\nu$-measure because its integer translates cover the circle. A nondegenerate fiber would have interior and be $\nu$-null, as its image is a singleton of Haar measure zero. Thus all fibers are singletons. The continuous bijection $\phi$ from the compact circle onto itself is a homeomorphism and conjugates $T$ to $S$.
