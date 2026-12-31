# Theorem 30.13 — Ultraproducts with a cardinality quantifier

**Label:** Theorem 30.13

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/part11-s01-cardinality-quantifiers.tex#L50)

**Status:** Solved

Take $F$ to be an ultrafilter on $I$, as required by the ultraproduct notation. Ordinary term evaluation, atomic formulas, Boolean operations and ordinary quantifiers satisfy the usual ultraproduct induction. For the additional step let $T_i$ be the set of individual witnesses for the matrix in factor $i$, and $J=\{i:|T_i|\ge m\}$.

If $J\in F$, choose injections $e_i:m\to T_i$ for $i\in J$. For each $\alpha<m$ choose a product function equal to $e_i(\alpha)$ on $J$ and arbitrary elsewhere. Distinct indices give functions disagreeing on $J$, hence different classes. The induction hypothesis makes every such class a witness, giving at least $m$ witnesses.

If $J\notin F$, choose one representative of each witness class in the ultraproduct. Restrict it to $I\setminus J$ and replace entries outside $T_i$ by a new marker. Distinct representatives from different classes retain different images. Indeed their disagreement set, their two matrix truth sets and $I\setminus J$ all belong to $F$, so their intersection contains a coordinate with different genuine witnesses. The number of witnesses is therefore at most $\prod_{i\notin J}(|T_i|+1)<m$ by $|I|<\pi m$ and the definition of $\pi m$. This proves the new induction step in both directions.
