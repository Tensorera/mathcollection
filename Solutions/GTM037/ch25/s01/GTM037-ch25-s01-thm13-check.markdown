# Theorem 25.13. — Characterization of quasivarieties

**Label:** Theorem 25.13.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s01-quasivarieties.tex#L28)

**Status:** Solved

With the negative clauses allowed in 25.12, products in this characterization must have nonempty index sets. Otherwise the empty product makes every atom true and can violate a purely negative clause. For example, the class defined by $\forall x\,\neg R(x)$ satisfies (i) and (iv) but excludes that product.

(i) implies (ii) under the nonempty convention. Atomic truth in a product means truth in every coordinate. Consequently an atomic conclusion follows coordinatewise whenever its atomic premises hold. A conjunction forbidden by a negative clause cannot hold in the product, since it would hold in any coordinate. Atomic clauses are immediate. All the axioms are universal.

(ii) implies (iii) by 25.2, and (iii) implies (iv) by taking two factors. For (iv) implies (i), obtain a universal axiomatization from 25.2. Convert each matrix to conjunctive normal form and distribute its universal prefix over the clauses. Each clause has the form $\forall\bar x(C\to\bigvee_{j<m}D_j)$ with $C$ a conjunction of atoms and $D_j$ atomic. An empty consequent gives a negative Horn clause already. For $m>0$, some $\forall\bar x(C\to D_j)$ must hold throughout $K$. Otherwise choose a member and tuple witnessing the failure for each $j$. Their finite product belongs to $K$ by binary closure. The combined tuple satisfies $C$ but fails every $D_j$ in its designated coordinate, contradicting the original clause. Replace each clause by such a strengthening. All members satisfy the replacements, and the replacements imply all original clauses. This gives precisely $K$.

The last line of the source proof should identify $K$ with $\operatorname{Mod}\Delta$. Purely negative clauses may be retained as Horn clauses directly and need not be equational identities.
