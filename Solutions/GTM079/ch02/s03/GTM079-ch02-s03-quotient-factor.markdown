# §2.3 — invariant sub-sigma-algebras and quotient factors

**Label:** §2.3 — invariant sub-sigma-algebras and quotient factors

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s03-conjugacy-of-measure-preserving-transformations.tex#L70-L74)

**Choosing the partition.** By Definitions 2.1 and 2.3 there is a conull measurable $H\subset X$ isomorphic to a conull part of the completed interval-plus-atoms model. In particular the trace on $H$ is complete. The measure algebra is separable by rational intervals and finite sets of atoms, hence its metric subspace $\widetilde{\mathcal F}$ is separable. Choose $F_j\in\mathcal F$ with classes dense there. They generate $\mathcal F$ modulo zero, since for each $F\in\mathcal F$ we can choose approximations with summable symmetric-difference measures and their liminf agrees with $F$ almost everywhere.

Start with the code $(\chi_{F_j}(x))_j$. When $T^{-1}\mathcal F\subseteq\mathcal F$, use instead
$$
q(x)_{j,n}=\chi_{F_j}(T^nx),\qquad n\ge0.
$$
In either case append the bit $\chi_H(x)$, or its whole forward itinerary in the dynamical case. This separates $H$ from its complement and adds only conull events modulo zero. The target $Y$ is a countable product of binary spaces with Borel law $\nu=q_*m$. Thus $q^{-1}\mathcal B(Y)$ has precisely the classes of $\mathcal F$, by generation and, in the dynamical case, invariance. Take $\zeta$ to consist of the nonempty fibers, measurable by countability.

**The full quotient algebra.** Identify $X_\zeta$ with $q(X)$ and $\pi$ with $q$ onto this image. Give it all subsets $C$ with measurable preimage, and put $m_\zeta(C)=m(\pi^{-1}C)$ (composition, since the printed subtraction on line 74 is undefined). This is a probability by preservation of disjoint unions under preimage.

On $H$ use the standard model above. Inside any measurable $E\subset H$ there are countably many compact sets covering $E$ up to a null set on each of which $q$ is continuous. Indeed, for any $\epsilon>0$ take a compact subset of $E$ losing less than $\epsilon/2$ by inner regularity. For each bit $i\ge1$ retain compact subsets of its two level sets there losing in total less than $\epsilon 2^{-i-1}$. Intersect the retained unions over all bits. On this intersection each bit is continuous because its two level sets are relatively closed complements. Now let $\epsilon$ decrease to zero.

Apply this first to $H$. The union $D$ of the compact images is Borel, conull and contained in $q(H)$. Its preimage lies in $H$ by the added bit. Consequently all subsets of Borel null sets in $D$ have measurable preimages. Conversely for a quotient event $C\subset D$, apply the compact construction to $\pi^{-1}C$ and its complement in $\pi^{-1}D$. The two unions of images are disjoint Borel subsets of $C$ and $D\setminus C$ together covering $D$ up to a $\nu$-null set. Hence the quotient trace on $D$ is exactly the completed Borel trace. This proves both that the quotient is Lebesgue by the remarks after Definition 2.3 and that every measurable saturated set agrees modulo zero with a Borel pullback. Thus $\widetilde{\mathcal B(\zeta)}=\widetilde{\mathcal F}$.

**Dynamics.** The shift $S$ of all itineraries satisfies $qT=Sq$ everywhere, so each cell maps into one cell. On the image $T_\zeta=S|_{q(X)}$ satisfies $\pi^{-1}T_\zeta^{-1}C=T^{-1}\pi^{-1}C$, proving measurability and preservation for the full quotient algebra. This gives a factor under Definition 2.6.

Conversely work on the invariant conull domains of Definition 2.6. For $\phi:M_1\to M_2$ take the pullback algebra $\mathcal F=\phi^{-1}(\mathcal B_2|_{M_2})$. The identity $T_1^{-1}\phi^{-1}B=\phi^{-1}T_2^{-1}B$ gives invariance. Pullback by $\phi$ identifies the target measure algebra isometrically with $\widetilde{\mathcal F}$ and intertwines preimages. Pullback by $\pi$ does the same for the quotient just constructed. Composing one identification with the inverse of the other gives conjugacy, hence isomorphism by Theorem 2.6.

For the direct fiber description, shrink $M_2$ to the points whose entire forward orbit lies in its conull standard model, and restrict $M_1$ to their preimage within its own analogous invariant model. These restrictions are conull by measure preservation. The nonempty fibers are now measurable and label the quotient bijectively by $\phi(M_1)$. The compact argument above applies directly to $\phi$ using countably many separating basis sets on the interval-plus-atoms target (continuity follows from continuity of their indicator pullbacks). Thus the image contains a conull Borel set on which the quotient and target traces coincide. Intersect that set with all its forward-time preimages to get a conull forward-invariant set. On it the labeling is a measure-space isomorphism intertwining the maps.

**Limits of the wording.** Equality modulo zero alone does not imply the asserted pointwise refinement. On the Lebesgue interval take $\mathcal F=\mathcal B$, merge just $0,1$ into one cell and leave all other points singletons. Saturation changes sets by at most two points, but the measure-preserving transposition of $1$ and $1/2$ splits the merged cell between two cells. Even the singleton example presupposes measurable points, guaranteed on the standard conull part only (one could adjoin an indivisible two-point null set).

Even the Lebesgue property of the quotient needs care for arbitrary partitions. Partition the Lebesgue circle into orbits of an irrational rotation. The cells are countable and null, while measurable saturated events have probability zero or one by ergodicity (each nonzero Fourier frequency of an invariant indicator must vanish). Thus the saturated algebra agrees modulo zero with the trivial algebra. The quotient cannot be Lebesgue since a Lebesgue space with only zero-one probabilities has a point of mass one by Definition 2.3, whereas each quotient point has mass zero.

Finally the sigma-algebra literally generated by the individual fibers may be too small. For the identity factor of the Lebesgue interval the fibers are singletons, whose generated sigma-algebra is countable–cocountable and cannot contain an interval of measure $1/2$ even modulo null sets. Thus that literal construction fails. The pullback construction proves the intended classification modulo zero.
