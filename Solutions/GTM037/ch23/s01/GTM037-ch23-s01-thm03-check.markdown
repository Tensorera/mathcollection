# Theorem 23.3 — Feferman–Vaught reduction

**Label:** Theorem 23.3

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch23-chapter-23-generalized-products.tex#L76)

**Status:** Solved

Induct on the product formula, initially using the intended arity convention explained in 23.1. We construct an index formula $\Phi$ and factor formulas $\psi_j$ whose coordinate truth sets determine the product formula. Lemma 23.2 makes the output partitioning whenever required.

For an atomic product relation, take its defining sequence and substitute the displayed argument variables for its factor variables, renaming bound variables first. The required equivalence is the definition of the generalized relation. For equality $v_i=v_j$ take the index test $X=1$ on the factor equality $v_i=v_j$. If an argument variable is absent from all factor formulas but occurs syntactically in the product atom, add its tautological equality as a conjunct of a factor formula. This preserves the truth sets and ensures the requested free-variable equality.

Negation replaces $\Phi$ by $\neg\Phi$. For a binary Boolean connective concatenate the two factor lists, rename the second list's index variables to new positions, and apply the same connective to the two index formulas. The inductive equivalences prove correctness. Apply 23.2 to refine the combined list into a partition.

For an existential quantifier $\exists v_i\chi$, start with a partitioning reduction $(\Phi,\psi_0,\ldots,\psi_n)$ of $\chi$. Put $\mu_j=\exists v_i\psi_j$ and write $U_j=K_{\mu_j}(f)$. The new index condition is $\exists X_0\cdots\exists X_n(\operatorname{Part}(X_0,\ldots,X_n)\land\bigwedge_j X_j\subseteq U_j\land\Phi(X_0,\ldots,X_n))$. Here the partition condition requires pairwise disjointness and union one, allowing empty parts. All inclusions are Boolean algebra formulas.

A product witness for $v_i$ supplies the partition formed by the truth sets of the $\psi_j$ after substitution. Each part is contained in the corresponding $U_j$. Conversely, for a partition satisfying the index condition, choose at each coordinate in $X_j$ a witness for $\psi_j$. These choices assemble into one product element. Partitioning of the factor formulas ensures its truth sets are exactly the prescribed $X_j$. This proves the existential step. Universal quantification follows by negation, and 23.2 supplies a partitioning final list. The new factor formulas remove precisely the quantified free variable, with harmless equalities available to retain other syntactic occurrences.

All operations are finite syntactic constructions. If the printed arity in 23.1 is used literally, first treat each relation as the corrected higher-arity relation with the omitted argument existentially quantified. The existential construction just proved then handles that convention too. The reduction is effective and satisfies (i)–(iii).
