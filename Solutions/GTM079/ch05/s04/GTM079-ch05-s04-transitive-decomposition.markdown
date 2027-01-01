# §5.4 — Decomposition into topologically transitive pieces

**Label:** §5.4 — Decomposition into topologically transitive pieces

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s05-remarks.tex#L32-L38)

Suppose $x$ has dense bilateral orbit and $X$ is covered by closed invariant sets $E_\alpha$. Some $E_\alpha$ contains $x$, hence its whole orbit and its closure $X$. Thus there is no such cover by proper closed invariant sets. The displayed claim needs that qualification, since the one-set cover always exists. Every nonempty minimal piece is transitive by definition.

The reference to Remark (1) is problematic. Its example is itself transitive and therefore admits the single-piece decomposition. A genuine failure of a partition into transitive closed pieces is obtained by taking two copies of that example and identifying their fixed point $0$. The quotient is compact metrizable, and the two maps descend to a homeomorphism. Any closed invariant piece containing an interior point of one copy contains that whole copy by orbit closure. The analogous piece for the other copy must meet it at the shared endpoint. A partition therefore forces one piece containing both copies, yet no orbit is dense in their union because each orbit stays in a single closed copy.

Disjointness matters here. If overlaps are allowed, every homeomorphism has a transitive cover by bilateral orbit closures. In Remark (1) “interior” above means a point other than the two endpoints. The glued space can be realized on the real line by reflecting the second copy through zero.

**Distal case.** Let $P$ be the pointwise closure of the powers of $T$ in $X^X$, compact by Tychonoff's theorem. It is a semigroup under composition. Indeed $T^n q\in P$ for $q\in P$ by continuity of $T^n$, and $p\mapsto pq$ is continuous for fixed $q$, so $Pq\subset P$. All members are injective because each distinct pair has a uniform positive separation along its orbit.

For any $q\in P$, the compact subsemigroup $Pq$ contains a minimal nonempty compact subsemigroup $H$ by the nested intersection property and Zorn's lemma. For $h\in H$, $Hh$ is such a subsemigroup of $H$, hence equals $H$. Thus $\{u\in H:uh=h\}$ is also a nonempty compact subsemigroup and equals $H$. In particular $h^2=h$, so injectivity gives $h=\mathrm{id}$. Hence some $p\in P$ satisfies $pq=\mathrm{id}$. Now $Px$ is exactly the orbit closure by continuity of evaluation and compactness. If $y=qx$ then $x=py$, whence $Py=Px$. Thus distinct orbit closures partition $X$ into minimal closed invariant sets, and distality restricts to each.

**Axiom A case.** We use the standard hyperbolic shadowing lemma in its periodic form. For a compact hyperbolic invariant set and any sufficiently small $\epsilon>0$, there exists $\eta>0$ such that every periodic pseudo-orbit in the set with errors $d(Tx_i,x_{i+1})<\eta$ is traced within $\epsilon$ at all times by a periodic orbit in the ambient manifold. Axiom A gives hyperbolicity of $\Omega(T)$ and density there of periodic points. The tracing periodic points automatically belong to $\Omega(T)$.

Choose $\epsilon$ smaller than an expansive constant on $\Omega(T)$, using the standard expansiveness theorem for compact hyperbolic sets. On periodic points declare two points equivalent if there are finite pseudo-orbits of periodic points in both directions with arbitrarily small positive error bounds. Exact cycles give reflexivity and concatenation gives transitivity.

Any two periodic points $a,b$ at distance $<\eta$ are equivalent. Alternate long blocks of the orbits of $a,b$, each starting at the named point and lasting a whole number of periods, repeating periodically. Both jumps have error $d(a,b)$. Place the start of the $b$ block at time zero. As both lengths tend to infinity, take a subsequential limit $z$ of the tracing points at time zero. Then $z\in\Omega(T)$ and
$$
d(T^i z,T^i a)\le\epsilon\ (i<0),\qquad
d(T^i z,T^i b)\le\epsilon\ (i\ge0).
$$
These distances tend to zero at the respective ends. Otherwise a limit pair along times escaping that end would be distinct and remain within $\epsilon$ under every integer iterate, contradicting expansiveness. Thus for any desired tolerance follow $a$ to just before phase $-k$, jump to $T^{-k}z$, follow through time $k-1$, and jump to $T^k b$ for sufficiently large $k$, then follow to $b$. Periodicity permits the indicated phases. Approximate the finitely many intermediate orbit points of $z$ by periodic points, keeping errors below tolerance by continuity. Reversing the roles gives the other direction.

Distinct classes are therefore separated by at least $\eta$, so compactness gives finitely many and their disjoint closures cover $\Omega(T)$. Each class is invariant in both directions by exact periodic cycles. For two nonempty relatively open sets in one closure choose periodic class members in them. Join these in both directions by chains with errors below the shadowing threshold for a new tracing accuracy small enough that nearby points of the closure stay in the respective open sets, and smaller than $\eta$. Repeating the concatenation gives a periodic tracing orbit meeting both sets, since its point near the first member belongs to that class by separation. This open-set intersection property implies topological transitivity by Theorem 5.8.
