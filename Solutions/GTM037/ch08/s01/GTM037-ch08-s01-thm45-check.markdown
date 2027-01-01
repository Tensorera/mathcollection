# Theorem 8.45.

**Label:** Theorem 8.45.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L872) · [Lemma 8.42](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L811)

**Status:** Partial

The statement assigns $fs=1$ but supplies values of $g_s$ on pairs and writes formulas with two operands. For the stated arity the displayed binary truth table is not a truth function of that arity. The concluding reference to “Lemma 8.43” also appears to intend Lemma 8.42.

Under the correction $fs=2$, write $p\mid q$ for the connective with the displayed table. It has value $\neg(p\wedge q)$. Consequently $p\mid p$ has value $\neg p$, and $p\mid(q\mid q)$ has value $\neg(p\wedge\neg q)$, which is $p\to q$. These formulas meet the hypotheses of Lemma 8.42 and prove functional completeness for the corrected binary connective.

If the arity one is retained and a genuine unary truth function is substituted, every formula depends on at most one atom by structural induction, so functional completeness already fails on two atoms. The literal statement cannot be established without resolving the arity inconsistency.
