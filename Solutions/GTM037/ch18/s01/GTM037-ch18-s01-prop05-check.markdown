# Proposition 18.5. — Formal consistency as a consistency family

**Label:** Proposition 18.5.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L71)

**Status:** Solved

Put $\kappa=|C|$. Adding finitely many sentences preserves the bound on the number of constants used. Subsets of consistent sets are consistent, and contradictory pairs are impossible, proving (C0) and (C1). Adding a derivable sentence preserves consistency. Apply this to 18.2, conjunction elimination, universal instantiation, symmetry of equality and substitution of equals to obtain (C2), (C3), (C5), (C7) and (C8).

For (C4), inconsistency of both extensions would give proofs of both negated disjuncts by the deduction theorem, contradicting the given disjunction. For (C6), select a constant $c$ absent from the set and the existential sentence. If adjoining the witness instance were inconsistent, the original set would prove its negation. Replacing $c$ throughout the finite proof by a fresh variable and generalizing gives the negation of the existential sentence. For (C9), choose $c$ absent from the set and the primitive term $t$. If adjoining $c=t$ failed, the same replacement and generalization would prove $\forall x\,x\ne t$, contradicting $t=t$.

For (C10), any finite proof of a contradiction from the increasing union uses premises from one stage, contradicting consistency there. The support bound is assumed in (C10). Condition (C11) is part of the definition of the family.
