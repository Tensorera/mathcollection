# Theorem 27.17 — Ehrenfeucht–Mostowski construction

**Label:** Theorem 27.17

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L320)

**Status:** Solved

Skolemize the language, iterating if necessary to provide witnesses for all formulas of the expanded language. This uses at most $|\operatorname{Fmla}_L|$ symbols. Expand an infinite model of $\Gamma$ by choosing the witnesses. Add names $d_a$ for $a\in A$, require them pairwise distinct, and for every expanded-language formula require its values on any two strictly increasing lists of names of the same length to agree.

For a finite fragment, order the infinite model arbitrarily. In succession color the finite subsets of the appropriate size by the truth of each of the finitely many relevant formulas on their increasing enumerations. Repeated application of 27.14 leaves an infinite set homogeneous for all these tests. Interpret the finitely many relevant names in their prescribed order inside this set. Thus compactness gives a model of all requirements, with the named elements identified with $A$ by renaming.

Take the Skolem hull of $A$ in this model, including the interpretations of the language constants. If $A$ is empty one may instead start with a singleton generator, since its order has only the identity automorphism. The hull is elementary by the Skolem witness criterion, has size at most $|\operatorname{Fmla}_L|+|A|$ by counting finite terms, and its reduct $B$ satisfies $\Gamma$. Indiscernibility of the named elements follows from the requirements and 27.16.

For an order automorphism $f$ define $t(\bar a)\mapsto t(f\bar a)$ on the hull. Equalities between two term values are formulas on their combined parameter tuple, so indiscernibility makes the map well defined. The same reasoning preserves and reflects relation instances, and term composition preserves operations. The map from $f^{-1}$ is its inverse. It therefore restricts to the required automorphism of the reduct extending $f$.
