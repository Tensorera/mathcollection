# Application of 27.6 — Omitting arithmetic types

**Label:** Application of 27.6

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L108)

**Status:** Solved

If a complete unary type is inconsistent with $P$, every model of $P$ omits it. Otherwise a realization over $P$ exists by 27.3 and completeness of the type identifies it with the resulting full type. No formula of it is atomic over $P$ by the incompleteness argument in 27.5. Apply 27.6 to obtain a countable omitting model, refuting the proposed infinitary existential consequence.

For a denumerable $A\models P$, enumerate its elements as $a_1,a_2,\ldots$, using positive indices so no element is skipped. At arity $n\ge1$ take the full type of the constant tuple $(a_n,\ldots,a_n)$. All are nonisolated over $P$, so one countable $B\models P$ omits all of them. If $b\in B$ had the unary type of $a_n$, then substituting the same variable for each free variable of any $n$-variable formula would show that $(b,\ldots,b)$ realizes that $n$-type. This contradicts omission. Thus every cross-model pair differs on some unary formula. The source's enumeration starting at zero needs reindexing or repetition to cover $a_0$.
