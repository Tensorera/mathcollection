# Theorem 30.6 — Interchanging relation and individual quantifiers

**Label:** Theorem 30.6. — (1)–(4)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s02-second-order-logic.tex#L18)

**Status:** Solved

Fix all other assignments and rename shadowed binders. In (1) both sides ask for a pair in $A\times\mathcal P(A^j)$ satisfying the matrix. In (4) both require satisfaction for every such pair. For (2), if every $a$ admits $R_a$, choose these relations and set $S=\{(\bar b,a):\bar b\in R_a\}$. Formula induction shows that the transformed matrix with $x=a$ and relation $S$ agrees with the old one using its slice $R_a$. Conversely each proposed $S$ provides such a slice for every $a$. For (3) apply (2) to $\neg\psi$ and negate both sides, obtaining $\exists x\forall R\psi\leftrightarrow\forall S\exists x\psi'$. The fresh symbol and renaming ensure the slice coordinate continues to denote the specified $x$. The displayed numbering in the source places some tags next to adjacent equations.
