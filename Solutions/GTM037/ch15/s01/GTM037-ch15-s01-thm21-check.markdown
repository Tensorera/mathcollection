# Theorem 15.21. — Tarski's undefinability theorem

**Label:** Theorem 15.21.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L416)

**Status:** Solved

Suppose a formula $T(x)$ defines in standard arithmetic $\mathfrak A$ precisely the Gödel codes of true arithmetic sentences. Every unary recursive function is syntactically definable in $P$ by 14.20. Apply 15.20 over $P$ to $\neg T(x)$, obtaining a sentence $L$ with

$$P\models L\leftrightarrow\neg T(\overline{\ulcorner L\urcorner}).$$

Since $\mathfrak A\models P$, that equivalence holds in $\mathfrak A$. But the assumed definition gives $\mathfrak A\models T(\overline{\ulcorner L\urcorner})$ exactly when $\mathfrak A\models L$. Combining the two equivalences says that $L$ is true exactly when it is false. This contradiction rules out an elementary definition of the truth-code set.
