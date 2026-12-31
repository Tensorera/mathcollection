# §4.12 — An exact one-sided Markov chain that is not Bernoulli

**Label:** §4.12 — An exact one-sided Markov chain that is not Bernoulli

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s12-non-invertible-transformations.tex#L28)

Use the stationary two-state chain with rows $(1/2,1/2)$ and $(1/3,2/3)$. Its stationary vector is $(2/5,3/5)$ and detailed balance makes its reversed transition matrix identical. Powers converge to the stationary row because the second eigenvalue is $1/6$. For an event involving coordinates through $r$, conditioning on the future from $n>r$ reduces by the Markov property to conditioning on state $n$. The reversed transition powers over $n-r$ steps show that these conditional probabilities converge uniformly to the event probability. Approximation by cylinders gives trivial tail.

Given the shifted sequence, the missing symbol has the reversed transition law from its first state. The unordered preimage weights therefore have two distinct values on positive-measure sets. For every one-sided Bernoulli shift they are constant almost everywhere. Uniqueness of conditional measures makes this discrepancy invariant under conjugacy.
