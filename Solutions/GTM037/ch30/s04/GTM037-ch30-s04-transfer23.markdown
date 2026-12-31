# Theorem 30.9 — Assignment transfer (23)

**Label:** (23)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L249)

**Status:** Solved

The assignments in the printed conclusion are reversed. With $x$ valued in the typed parts of $B$ and $y(\alpha)=f^\tau(x(\alpha))$ for variables of type $\tau$, the assertion is

$$B\models\psi^*[x]\quad\Longleftrightarrow\quad\mathfrak A_G^*\models\psi^*[y].$$

The maps are bijections from $T^{\tau B}$ to $G^\tau$. For typed arguments, $S_B^\tau(\bar u,r)$ holds iff the image tuple belongs to $f^\tau(r)$, using lower-type injectivity for the reverse implication. Constant sections satisfy the same equivalence by their representing codes. Equality is preserved and reflected by injectivity. This proves the atomic cases, including equality with a constant by pointwise comparison on the typed product. Auxiliary argument witnesses transfer by the same bijections. Negation, conjunction and disjunction commute with the translation. For a guarded universal, every allowed update of $x$ corresponds to exactly one update of $y$ and conversely. Apply induction to each pair of updates. Untyped objects never need to be transferred because membership and constant predicates are typed and quantifiers are guarded.
