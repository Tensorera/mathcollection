# Lemma 17.9. — Combining proof codes

**Label:** Lemma 17.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch17-unprovability-of-consistency.tex#L400)

**Status:** Solved

Let $p,q$ certify $\chi\to\psi$ and $\chi$, respectively. Concatenate their sequences and append the singleton sequence containing the code of $\psi$. This is an elementary operation on codes. To verify (10) inside arithmetic, split a line index according to the two block lengths. In the first block the old justification is unchanged. In the second, axiom membership is unchanged and each earlier premise index is increased by the first block length. This preserves strict inequality of indices and the formulas referred to, for both generalization and modus ponens. The new final line uses the last lines of the two blocks by modus ponens. The sequence length and entry identities used here follow by induction from concatenation. Thus (9) certifies the resulting proof and its last formula. Existentially quantifying the input proof codes and using the constructed code as output witness gives the required implication.
