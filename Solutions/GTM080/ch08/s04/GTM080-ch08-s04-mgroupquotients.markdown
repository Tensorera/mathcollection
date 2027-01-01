# 8.4.10 — quotients of M-groups

**Label:** 8.4.10 — quotients of M-groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch08-s11-groups-whose-representations-are-monomial.tex#L38-L40)

Let $Q=G/K$ with $G$ an M-group. First work over $\mathbb C$. Inflate an irreducible $Q$-module to $G$. It stays irreducible, so it is induced from a one-dimensional module $L$ of some subgroup $H$. The summands $L\otimes t$ indexed by the right cosets $Ht$ are lines permuted by $G$. Since $K$ acts trivially, it fixes the line for $H$, giving $K\le H$, and it acts trivially on that line, so $L$ descends to $H/K$. The coset basis now exhibits the original $Q$-module as induced from the descended linear module.

To cover the definition for all algebraically closed fields, the same argument works whenever the characteristic does not divide $|G|$. For a remaining characteristic $p\nmid|Q|$, use the complex monomial realizations of the irreducibles of $Q$ just obtained. Their matrices have nonzero entries among the $e$th roots of unity, where $e$ is the exponent of $Q$. Reduce these entries by a ring map $\mathbb Z[\zeta_e]\to F$ taking $\zeta_e$ to a primitive $e$th root. Such a map exists because $p\nmid e$ and the cyclotomic factors of $t^e-1$ remain disjoint. The resulting modules are still induced from linear modules.

For two such induced modules the dimension of their intertwiner space is unchanged by this reduction. In their coset bases an intertwiner is a matrix whose entries are related along each orbit of $Q$ on pairs of basis lines by multiplication by $e$th roots of unity. One entry per orbit can be chosen freely precisely when every stabilizer multiplier is one. Otherwise the entries on the orbit must vanish. Reduction preserves these equalities since the map on roots is injective. The dimensions are therefore one for equal complex types and zero for distinct ones, by Schur's lemma. Semisimplicity over $F$ now makes the reduced modules irreducible and pairwise inequivalent. There are as many as the class number of $Q$, hence they exhaust the irreducible types. Thus $Q$ is an M-group in the stated field-independent sense.
