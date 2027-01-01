# Theorem 27.9 — Countable atomic models and elementary primeness

**Label:** Theorem 27.9

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L138)

**Status:** Solved

If $A$ is elementarily prime, embed it into a countable model of $\Gamma$ supplied by downward Löwenheim–Skolem. Hence $A$ is countable. The full type of any tuple in $A$ is realized in every model of $\Gamma$ by elementary embedding. If it contained no atomic formula, 27.6 would produce a model omitting it. Thus (ii) holds.

Conversely enumerate $A$ as $a_0,a_1,\ldots$, with repetitions if finite, and let $B\models\Gamma$. Construct $b_i$ so corresponding initial tuples have identical complete types. The empty tuples agree by completeness. Given agreement through length $n$, choose an atomic formula $\theta(\bar x,y)$ satisfied by $(a_0,\ldots,a_n)$. The old tuple satisfies $\exists y\,\theta$, so the corresponding tuple in $B$ has a witness $b_n$. Since $\theta$ decides every formula, the extended tuples have equal types. Equality formulas ensure the union $a_i\mapsto b_i$ is well defined and injective. Every formula with finitely many parameters is tested at some initial tuple, possibly after variable substitution, so this map is elementary.
