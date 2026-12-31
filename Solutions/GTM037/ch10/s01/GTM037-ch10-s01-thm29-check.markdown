# Theorem 10.29 — Verification of the enumeration procedure

**Label:** Theorem 10.29

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L566)

**Status:** Solved

At stage $k$ simulate the premise and formula enumerators for $k$ computation steps. Their finite output sets are $A_k,B_k$. Test all nonempty sequences of at most $k$ members of $B_k$ as formal proofs using $A_k$ as the permitted extra premises. Logical axiom recognition and checking earlier-line references for detachment and generalization are effective. The stage therefore finishes even when one enumerator has only finitely many outputs.

Every output is a theorem because $A_k\subseteq\Gamma$. Conversely a proof uses finitely many formulas and finitely many premises. Choose $k$ at least its length and large enough that all these formulas and premises have appeared in the appropriate enumerations. Its sequence is tested successfully at that stage. Thus the outputs are precisely the $\Gamma$-theorems, with harmless repetitions.
