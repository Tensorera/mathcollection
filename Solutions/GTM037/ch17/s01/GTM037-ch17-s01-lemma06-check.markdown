# Lemma 17.6. — Evaluation at numerals

**Label:** Lemma 17.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch17-unprovability-of-consistency.tex#L303)

**Status:** Solved

Induct on the construction of the symbol. Zero and successor evaluate by the definition of numerals. The addition and multiplication equations reduce the second numeral one successor at a time. For absolute difference prove the true comparison of the two numerals and the corresponding addition equality. For division by zero use the first defining clause, and for a positive divisor verify $qy\le x<(q+1)y$ by numeral arithmetic. Uniqueness in each definition gives the claimed value. Projections return the selected numeral.

For a composition, evaluate each inner symbol by induction and substitute the resulting equalities into the outer operation, to which the induction hypothesis also applies. For a bounded sum or product perform a second induction on the numerical bound. The initial values are zero and one, and the step uses the value of the inner operation at the preceding index followed by numeral addition or multiplication. These constructions also preserve totality and the declared arities, including constant values when there are no inputs.
