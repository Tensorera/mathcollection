# Theorem 8.44.

**Label:** Theorem 8.44.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L866) · [Lemma 8.42](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L811)

**Status:** Solved

Negation is already available as a primitive unary connective. For variables $p,q$ define the binary formula $\neg p\vee q$. Its truth value is zero exactly when $p$ is true and $q$ false, so it represents implication. Lemma 8.42 now gives functional completeness for the finite nonempty variable sets under discussion.

Equivalently, translate an ordinary formula by leaving atoms unchanged, translating negation recursively, and translating $\alpha\to\beta$ into $\neg\alpha^*\vee\beta^*$. Induction shows preservation of every truth value. Theorem 8.41 supplies an ordinary formula for each desired truth function, and the translation realizes it using the requested connectives.
