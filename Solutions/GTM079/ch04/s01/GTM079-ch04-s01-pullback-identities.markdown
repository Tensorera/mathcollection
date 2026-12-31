# Definition 4.4 — inverse-image identities

**Label:** Definition 4.4 — inverse-image identities

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s01-partitions-and-subalgebras.tex#L34-L60)

Fix $n\ge0$ and write $P(B)=(T^n)^{-1}B$. Inverse images preserve complements, arbitrary unions and intersections. Consequently the inverse images of the cells of a finite partition form a partition after empty cells are discarded, and the inverse images of a sigma-algebra form a sigma-algebra.

Every member of a finite algebra $\mathcal A$ is a union of atoms. Its preimage is therefore the union of the corresponding inverse-image atoms. Conversely every union of those preimages is the preimage of the corresponding union. The nonempty inverse-image atoms are disjoint and minimal in the resulting algebra. This proves $\xi(P\mathcal A)=P\xi(\mathcal A)$ and $\mathcal A(P\xi)=P\mathcal A(\xi)$.

Since $P(A\cap C)=P(A)\cap P(C)$, the join partition satisfies $P(\xi\vee\eta)=P\xi\vee P\eta$. The atom correspondence then gives $P(\mathcal A\vee\mathcal C)=P\mathcal A\vee P\mathcal C$. The algebra identity also holds for arbitrary sub-sigma-algebras: the sets whose preimages lie in $P\mathcal A\vee P\mathcal C$ form a sigma-algebra containing both families, and the reverse inclusion follows from containment of the generators.

If $\xi\le\eta$, preimages of the corresponding cell unions show $P\xi\le P\eta$. Finally $\mathcal A\subseteq\mathcal C$ directly implies $P\mathcal A\subseteq P\mathcal C$. These arguments include $n=0$ and use no inverse point map.
