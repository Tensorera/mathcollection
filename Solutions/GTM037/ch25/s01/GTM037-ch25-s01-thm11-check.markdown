# Theorem 25.11 — Tarski's finite-substructure criterion

**Label:** Theorem 25.11

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s01-universal-sentences.tex#L202)

**Status:** Solved

(i) implies (ii). Universal sentences pass to substructures. Every finite tuple in a nonempty directed union lies in one member, where the universal matrix holds. Quantifier-free absoluteness gives its truth in the union.

(ii) implies (iii). In a purely relational signature every nonempty finite subset carries the induced substructure. These substructures form a directed family under inclusion, with union the whole structure. Apply (ii).

(iii) implies (i). For every isomorphism type of finite structure $D$ outside $K$, form a formula $\delta_D$ on one variable per element, asserting their pairwise distinctness and every positive or negative relation fact on them, including nullary facts. Finiteness of both the signature and $D$ makes this a finite formula. The universal sentence $\forall\bar x\,\neg\delta_D$ excludes exactly structures containing an induced copy of $D$. Every member of $K$ satisfies all these exclusions by substructure closure. Every structure satisfying them has all its finite substructures in $K$, so belongs to $K$ by (iii).
