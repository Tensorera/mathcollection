# Theorem 30.1. — Undefinability of weak arithmetic consequence

**Label:** Theorem 30.1.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-weak-second-order-logic.tex#L27)

**Status:** Solved

Let $C$ assert that every nonempty finite set has a member whose successor lies outside it. In $Q^w+C$ each predecessor chain stays inside a finite set and cannot repeat, hence reaches zero. The numeral map is consequently bijective and the arithmetic recursions make it an isomorphism. Standard arithmetic satisfies both axioms. Thus even with the printed $Q^w$ we have $\mathbb N\models\psi$ iff $Q^w\models C\to\psi$.

The code transformation for this implication is recursive and its graph is arithmetically definable. A weak definition of the consequence set would therefore give a weak truth predicate $T$ for all weak sentences of arithmetic. Let $d(n)$ substitute the numeral for $n$ into the one-free-variable formula coded by $n$, with a fixed default for bad codes. Its graph $D$ is arithmetically definable. Take $\delta(x)=\exists y(D(x,y)\land\neg T(y))$ with fresh bound variables and let $e$ code $\delta$. Then $\delta(\bar e)$ holds iff $T(d(e))$ fails, although $d(e)$ codes that very sentence. This contradiction proves the assertion.
