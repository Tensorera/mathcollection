# Proposition 19.32. — Elementary extensions realize the elementary diagram

**Label:** Proposition 19.32.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch19-elementary-equivalence.tex#L476)

**Status:** Solved

For any formula $\varphi(\vec v)$ and tuple $\vec a$ from $A$, replacing its free variables by the corresponding constants gives a sentence whose truth in the named expansion is exactly the truth of $\varphi(\vec a)$ in the original structure. This follows first by induction on terms, then on formulas. Atomic evaluation uses the prescribed constant interpretations, Boolean operations preserve the equivalence, and quantifiers vary the same bound-variable values on both sides after renaming bound variables to avoid capture.

Every sentence of the expanded language uses only finitely many new constants. Replacing those constants by fresh variables represents it in the preceding form. If the sentence belongs to the elementary diagram, its parameter formula holds in $\mathfrak A$. Elementarity gives the same formula in $\mathfrak B$ on those parameters. The substitution equivalence then gives truth of the original expanded sentence in $(\mathfrak B,a)_{a\in A}$.
