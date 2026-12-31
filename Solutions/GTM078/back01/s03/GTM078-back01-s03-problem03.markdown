# Recent Developments and Open Problems §3 Problem 3

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s03-decidability-questions.tex#L6-L13)

**Label:** Recent Developments and Open Problems §3 Problem 3

**Status:** Partial

Here is a necessary effectivity condition and a family of positive and negative cases. If the full first-order theory of $V$ is decidable, its equational theory is decidable by applying that algorithm to universal closures of equations. For a locally finite variety of finite type this also permits effective construction of each finitely generated free algebra. Begin with the variables and constants, repeatedly close the retained terms under basic operations, and use the decision algorithm for identities to discard duplicate term classes. Local finiteness makes this procedure terminate, yielding the operation tables.

For the empty signature, the variety of all nonempty sets is locally finite and has decidable theory. A sentence of quantifier rank $q$ has the same truth value in any two sets of size at least $\max(1,q)$, by extending partial bijections one new point at a time for $q$ quantifier choices. Testing sets of sizes $1$ through $\max(1,q)$ therefore decides validity. By contrast distributive lattices are locally finite, since each finitely generated one consists of values of finitely many disjunctive normal forms. Their first-order theory is undecidable by V§5 Corollary 5.15.

The source further records the reduction for locally finite congruence-modular varieties to a discriminator and modular Abelian decomposition and, in its effective finite-generator setting, to a module theory. The observations above do not supply a structural classification of all locally finite varieties of finite type.
