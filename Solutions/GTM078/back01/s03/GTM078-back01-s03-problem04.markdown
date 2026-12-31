# Recent Developments and Open Problems §3 Problem 4

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s03-decidability-questions.tex#L19-L21)

**Label:** Recent Developments and Open Problems §3 Problem 4

**Status:** Partial

For a finitely based variety of finite type there is a useful equivalent effective condition. Its finite-member theory is decidable iff there is a computable function $b(n)$ such that every sentence of length at most $n$ failing in a finite member fails in one with at most $b(n)$ elements. Fix a finite-alphabet encoding of formulas for this assertion.

Given the bound, enumerate all operation tables up to that size and test the finite equational basis and the sentence directly. Conversely, given a decision procedure, list the finitely many sentences of length at most $n$. For each declared invalid on finite members, search finite operation tables in increasing order until a counterexample appears. Every such search terminates. The maximum of the found sizes and $1$ gives $b(n)$.

For example pure sets have such a bound by the quantifier-rank argument of Problem 3. Finite distributive lattices have undecidable theory because the interpretation in V§5 Corollary 5.15 sends every finite graph to the finite lattice of lower sets of a finite poset. The semantic-embedding criterion there therefore applies already to the finite members. This establishes specific cases and the effective criterion under finite basability, without a classification for all varieties of finite type.
