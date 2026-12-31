# Proposition 8.33 (i)–(ii)

**Label:** Proposition 8.33 (i)–(ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L603) · [Definition 8.30](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L545) · [Definition 8.32](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L570)

**Status:** Solved

The converted Definition 8.30 displays conjunction and biconditional but omits the definition of disjunction. Use the standard abbreviation $\alpha\vee\beta=(\neg\alpha\to\beta)$, which has the truth condition stated in Proposition 8.31. The conclusions below are independent of the choice of any truth-equivalent abbreviation, as the valuation argument shows.

Write $A=\varphi^d$, $B=\psi^d$. For (i), expanding conjunction gives $(\varphi\wedge\psi)^d=\neg(\neg A\wedge\neg B)$. This is true precisely when at least one of $A,B$ is true, so it is equivalent to $A\vee B$.

For (ii), $(\varphi\vee\psi)^d=(\neg\varphi\to\psi)^d=\neg\neg A\wedge B$. This is true precisely when both $A$ and $B$ are true, so it is equivalent to $A\wedge B$.

More generally, for the valuation $v'$ obtained by complementing every atomic value of $v$, structural induction gives $v(\theta^d)=1-v'(\theta)$. At implication the right side is $v'(\alpha)(1-v'(\beta))$, exactly the value of $\neg\alpha^d\wedge\beta^d$. The atomic and negation cases are immediate. Hence taking duals respects truth equivalence, justifying other equivalent definitions of disjunction. Completeness turns both established tautological biconditionals into the stated theorems.
