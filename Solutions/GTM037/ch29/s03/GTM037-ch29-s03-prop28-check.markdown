# Proposition 29.28. — Correctness of the many-sorted translation

**Label:** Proposition 29.28.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s03-many-sorted-logic.tex#L69)

**Status:** Solved

Use the union of the sort domains as the ordinary universe and interpret $P_s$ by $A_s$. Preserve the given relation tables and the values of each operation on its correctly sorted inputs. Complete the operation arbitrarily on other tuples using a fixed element of the union. The source's input condition should range over $i<m$ for an $m$-argument operation, with the output sort indexed by $m$. Every $P_s$ is nonempty, and the original typing of each operation proves the corresponding closure sentence of $\Gamma$, including nullary operations.

For a sorted assignment, term induction gives the same value in both structures and membership in the term's specified sort. Thus only the correctly sorted part of every operation is used. Equations and relation instances agree by this assertion and the unchanged relation tables. Boolean connectives preserve agreement. For $\forall v_i^s\,\theta$ the guarded ordinary quantifier tests exactly values in $P_s=A_s$ and the induction hypothesis applies to each modified assignment. Existentials use conjunction with the guard. This proves the two semantic assertions. For uncountably many sorts, each finite expression can use its own injective renaming of the finitely many variables involved into ordinary variables.
