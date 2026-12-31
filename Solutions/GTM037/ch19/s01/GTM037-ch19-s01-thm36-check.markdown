# Theorem 19.36 — Tarski's elementary union theorem

**Label:** Theorem 19.36

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch19-elementary-equivalence.tex#L526)

**Status:** Solved

Put $\mathfrak U=\bigcup\mathbf K$. The family is directed by substructure inclusion by 19.15, so 19.35 gives $\mathfrak A\subseteq\mathfrak U$ for every member. Induct on formulas, proving agreement with $\mathfrak U$ simultaneously for all members and their parameter tuples. Atomic formulas agree by 19.5 and the substructure property. The Boolean steps follow from the truth tables.

Suppose $\mathfrak U\models\exists x\,\varphi(x,\vec a)$ with $\vec a$ from $A$. Choose a witness $b$ in a member $\mathfrak B$. Directedness gives $\mathfrak C\in\mathbf K$ with $\mathfrak A,\mathfrak B\preccurlyeq\mathfrak C$. The induction hypothesis transfers $\varphi(b,\vec a)$ from $\mathfrak U$ to $\mathfrak C$. Thus the existential formula holds in $\mathfrak C$ and by elementarity in $\mathfrak A$. Conversely a witness in $A$ transfers to $\mathfrak U$ by the induction hypothesis on the matrix. Universal quantification follows by negation. Therefore each member is elementary in the union.
