# Theorem 4.30

**Label:** Theorem 4.30

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L86-L108)

Work first with a two-sided Bernoulli shift on a nontrivial probability base, under the standing convention on line 86. Let $X_j$ denote the coordinate maps and $\mathcal K=\sigma(X_j:j\ge0)$.

**(i)** For the left shift, $T\mathcal K=\sigma(X_j:j\ge-1)$, so $\mathcal K\subseteq T\mathcal K$. The inclusion is strict modulo zero whenever there is a state event of probability strictly between zero and one, since the corresponding coordinate $-1$ event is independent of $\mathcal K$.

**(ii)** The algebra $T^n\mathcal K$ contains all coordinates at indices at least $-n$. The join over $n\ge0$ consequently contains every coordinate event and equals the product sigma-algebra.

**(iii)** If $A\in\bigcap_{n\ge0}T^{-n}\mathcal K$, then for every finite-coordinate cylinder $B$ one can choose $n$ beyond its largest coordinate. The event $A$ is measurable for the coordinates at least $n$, so independence gives $m(A\cap B)=m(A)m(B)$. The class of events $B$ satisfying this equality is a Dynkin system containing the generating cylinder intersection class. It is therefore the whole sigma-algebra. Taking $B=A$ gives $m(A)=m(A)^2$, proving triviality of the tail. The same argument works for classes modulo null sets.

A conjugating measure-algebra isomorphism transports the witness and all three identities to a Bernoulli automorphism. The one-point Bernoulli model is excluded by the section's standing nontriviality convention.
