# Chapter 8 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L222)

**Status:** Solved

In a finite space a disjoint family of atoms is countable, since only finitely many can have mass at least $1/k$ for each positive integer $k$. Take the supremum of masses of finite disjoint unions of atoms, including the empty union. Choose unions approaching this supremum and list their atoms in a sequence. Remove all earlier atoms from each term. Each remaining piece is either null or a full-mass atom. Keep the latter. Their countable union $A$ has the supremal mass by continuity from below and the choice of the approximants. The complement $B$ contains no atom, since adjoining one to a sufficiently large finite partial union would exceed the supremum. Any measurable subset of $A$ is the disjoint union of its positive intersections with those atoms and the countable union of its null intersections. This gives pure atomicity.

Perform the construction separately in each finite component. The unions of the respective $A$ and $B$ pieces are measurable by the direct sum definition. The union of componentwise null remainders is null because its indexed sum is zero. Atoms of the components remain atoms in the sum. Any positive set on the $B$ side meets some component in positive measure, where that intersection can be split into two positive pieces. In particular it cannot be an atom, since it contains a positive finite-measure subset and a finite atom cannot split. For two decompositions, $A\cap B'$ if positive would contain an atom by pure atomicity, contradicting atom-freeness of $B'$. Likewise $A'\cap B$ is null. Thus both parts are unique modulo null sets. Problem R covers the sigma-finite case.
