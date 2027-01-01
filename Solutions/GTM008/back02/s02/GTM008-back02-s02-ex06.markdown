# 6.

[Problem List, Section 2](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s02-problem-list-section-2.tex#L5) · [Definition 2.2](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch02-generic-sets.tex#L22)

**Status:** Solved

Condition 3 immediately implies the restricted condition. For the converse, suppose the class $A$ contains the downward closure $D_S=\{q\in P:(\exists s\in S)\ q\le s\}$ of each dense $S\in A$ under consideration. This holds in particular for a transitive ZF model containing the order, by Separation. Then $D_S$ is open and dense, so choose $q\in G\cap D_S$. Some $s\in S$ satisfies $q\le s$. Upward closure of $G$ gives $s\in G\cap S$.

Definition 2.2 allows an arbitrary class $A$, for which this closure is missing. Take $P=\omega$ with the reverse of the usual order, $S$ the odd numbers, $A=\{S\}$ and $G=\{0\}$. The set $S$ is dense because every number has a larger odd number, but is not open because its elements have even extensions. Thus the restricted test is vacuous. The set $G$ is compatible and upward closed in the given order but misses $S$. This disproves the unrestricted replacement.
