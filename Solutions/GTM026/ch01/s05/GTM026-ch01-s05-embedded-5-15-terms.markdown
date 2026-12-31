# Chapter 1, Section 5, 5.15 Example. (finite subsets)

**Label:** 5.15 Example. (finite subsets)

[Source, line 169](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L169)

**Status:** Solved

The statement about $\Omega$-terms requires passing to their classes modulo the semilattice equations. As raw strings $x$ and $x+x$ are different terms with the same variable set.

Send a variable to its singleton, $0$ to the empty set and a sum to union. The resulting finite subset is the set of variables of the term. Associativity, commutativity, idempotence and the identity law reduce every term to a sum listing each variable exactly once, with the empty sum denoting $0$. Thus equal subsets give equal classes. Conversely the finite subsets of $X$ under union with identity $\varnothing$ form a model, and evaluation at the singleton assignment is exactly this subset map, so different subsets give different classes. Every finite subset occurs. Evaluation in an arbitrary model takes the corresponding class to the supremum of the finite set of assigned elements.
