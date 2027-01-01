# Theorem 11.42 — Ground-term substructure

**Label:** Theorem 11.42 (ground-term substructure)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L853)

**Status:** Solved

Let $B$ be the set of values in $\mathfrak A$ of closed terms. It is nonempty because a Skolem expansion supplies constants, for example for the existential sentence $\exists x(x=x)$. If $b_j$ is represented by the closed term $t_j$, the value of $O(t_0,\ldots,t_{n-1})$ in $\mathfrak A$ is $O^{\mathfrak A}(b_0,\ldots,b_{n-1})$, hence lies in $B$. This expression depends only on the $b_j$, so the operation defined using representatives is well-defined and is exactly the restriction of the original operation. Relations are restricted to tuples in $B$.

Term induction now shows equality of term values in the substructure and original structure for assignments in $B$. Atomic truth and then quantifier-free truth agree by induction. In particular every ground sentence in the proposed set $\Gamma$ remains true in $\mathfrak B$.

If the existential Herbrand form holds in $\mathfrak B$, choose witnesses there and closed terms representing them. Substitution of those closed terms into the matrix gives a true ground instance, contradicting the corresponding negation in $\Gamma$. This supplies the contradiction required for Herbrand's finite-disjunction argument.
