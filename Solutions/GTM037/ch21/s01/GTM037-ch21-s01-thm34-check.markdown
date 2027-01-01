# Theorem 21.34. — Infinite atomic Boolean algebras

**Label:** Theorem 21.34.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L468)

**Status:** Solved

Work in the expansion naming the ambient atoms by $P$. An infinite atomic Boolean algebra has infinitely many atoms. Indeed if it had finitely many, their join would be one by atomicity, and every element would be the join of the subset below it, leaving only finitely many elements. Every finitely generated Boolean subalgebra is finite, since finitely many generators partition one into finitely many nonzero Boolean cells and every generated element is a union of cells.

For 21.32(i), let $a_1,\ldots,a_n$ be the atoms of a finite subalgebra of the first model. They partition one. Some may be ambient atoms, marked by $P$. At least one is unmarked, since otherwise the ambient algebra would have only finitely many atoms. In the second model partition one into $b_1,\ldots,b_n$ with the same pattern. Allocate one distinct ambient atom to each marked cell, two to each unmarked cell except one, and assign the remaining complement to the final unmarked cell. The complement contains infinitely many atoms. Map each finite join of $a_i$ to the corresponding join of $b_i$. The partition identities preserve joins, meets, complements and constants, while nonzero disjoint cells give injectivity. A join is an ambient atom exactly when it consists of a single marked cell, so the map preserves and reflects $P$.

For 21.32(ii), suppose the expanded model $A$ is a substructure of the expanded model $B$, and let $D$ be a finite subalgebra of $B$. Put $C=A\cap D$. Each atom $c$ of $C$ is partitioned by the atoms $d_1,\ldots,d_k$ of $D$ below it. We must construct a partition in $A$ with the same marked pattern.

If $c$ contains finitely many ambient $A$-atoms, it is their join by atomicity. Each remains an atom in $B$ because $P$ is preserved. Consequently every $B$-element below $c$ is a join of a subset of those finitely many atoms and already belongs to $A$. Use the original pieces in this case.

If $c$ contains infinitely many $A$-atoms, they remain distinct atoms in $B$, so the finite partition below $c$ has at least one unmarked part. Inside $A$ allocate singleton atoms for the marked parts, pairs of atoms for all but one unmarked part, and the remaining complement relative to $c$ for the last unmarked part. Repeat independently below each atom of $C$. The resulting map on the atoms of $D$ extends by joins to an embedding of expanded structures, as in (i). It fixes every atom of $C$ because its partition still joins to that atom, and therefore fixes $C$ pointwise.

Theorem 21.32 proves completeness of the expanded theory. The definitional expansion in 21.33 then gives completeness of the original theory of infinite atomic Boolean algebras.
