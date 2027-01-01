# V§5 Lemma 5.3 (Exercise)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s05-semantic-embeddings-and-undecidability.tex#L18-L50)

**Label:** V§5 Lemma 5.3 (Exercise)

**Status:** Solved

For interpretations in which all the needed intermediate constants have definable graphs, semantic embeddings compose. Suppose an interpretation $J$ of $H$ in $K$ has domain $D_J$ and defining formulas for its operations and relations. Translate a term $t$ to a formula $T_t(\bar x,z)$ asserting that its value is $z$ in that interpretation. For a variable use equality, for a constant its defining singleton formula, and for a composite existentially quantify the values of its arguments in $D_J$ and apply the defining graph of the outer operation. Translate atomic formulas by quantifying term values and testing the corresponding relation or equality. Commute the translation with propositional connectives and relativize quantifiers to $D_J$.

Induction on terms and formulas gives exactly the truth conditions in the interpreted copy of $H$. If an interpretation $I$ of $G$ in $H$ has domain formula $D_I$, its composite has domain $D_J(x)\wedge D_I^J(x)$ and translated operation and relation formulas restricted to that domain. Their correctness follows from the induction, and uniform formulas remain uniform for classes.

**Source defect.** Definition 5.2 allows constant symbols of the interpreted language to be assigned arbitrarily, without requiring their interpretations to be definable. With this literal provision and parameter-free defining formulas the lemma is false. Let $K$ be a two-element pure equality structure, let $H$ be its expansion by a distinguished constant $c$, and let $G$ be a one-element pure equality structure. Interpret $H$ in $K$ on the whole universe and choose $c$ arbitrarily, as permitted. Interpret $G$ in $H$ by $x=c$. But $K$ has no parameter-free definable singleton because its transposition is an automorphism. Thus $G$ cannot be interpreted in $K$ in this sense. Requiring definable intermediate constants, or allowing parameters throughout and carrying them through the composition, yields the valid transitivity assertion proved above.
