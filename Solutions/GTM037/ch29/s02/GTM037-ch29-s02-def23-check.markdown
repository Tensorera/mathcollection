# Definition 29.23. — Well-defined Skolem translation of choice terms

**Label:** Definition 29.23.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s02-the-hilbert-epsilon-operator.tex#L54)

**Status:** Solved

Each translated choice term has as its outer symbol a fresh Skolem symbol indexed by the quantified translated matrix and its least language stage. These symbols are disjoint from the original operations. The index recovers the bound variable and translated matrix, and the recursively translated subexpressions can be recovered by induction on the expression tree. Ordinary constructors retain their symbols and argument order. Thus the translation is injective on the indicated syntax, with the fixed convention for ordering free variables.

For a fixed parameter list, two assignments extending it agree on every free variable of $\exists v_i\varphi$. After giving $v_i$ any common value, they agree on the free variables of $\varphi$. The assignment-dependence lemma, proved simultaneously for choice terms and formulas by induction, gives the same defining subset in both cases. Therefore the prescribed Skolem value is independent of the extending assignment. The empty-set case must use the same index $S^k_{\exists v_i\varphi^*}$ as the nonempty case. Unused Skolem symbols may be assigned arbitrary values for 29.24.
