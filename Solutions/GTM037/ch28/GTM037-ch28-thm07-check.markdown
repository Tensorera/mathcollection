# Theorem 28.7 — Countable saturated models and type counts

**Label:** Theorem 28.7

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L135)

**Status:** Solved

For a consistent complete $\Gamma$, let $A$ be a countable $\aleph_0$-saturated model. Every finite fragment of an $r$-type over $\Gamma$ has existential closure true in $A$ by completeness. By 28.2 the type is realized in $A$. Distinct complete types have disjoint sets of realizing tuples, so there are at most $|A^r|$ of them, at most countably many.

Conversely assume consistency and (ii). A unary type in a language with $k$ additional constants corresponds to a $(k+1)$-type by viewing the constants as entries of a tuple. Thus 28.6(vi) holds with $m=n=\aleph_0$. The other requirements hold for $L'=L$, $\Gamma'=\Gamma$ and a countable rich expansion, since $\aleph_0^k=\aleph_0$ for positive finite $k$. This gives (i) without requiring completeness in this direction.

The source omits a necessary qualification. For an incomplete theory take the empty theory in a language with countably many unary predicates $R_i$. A singleton with every predicate empty is saturated by 28.4, but every subset of $\omega$ gives a distinct unary type by prescribing exactly which predicates hold on a singleton. Thus (i) does not imply (ii) as printed. Also an inconsistent theory satisfies (ii) vacuously but has no model. The equivalence is valid for consistent complete theories.
