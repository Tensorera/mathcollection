# Proposition 10.40. — Scope endpoints

**Label:** Proposition 10.40.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L741)

**Status:** Solved

Induct on the formation of the ambient formula. In an atomic equality the equality symbol begins the entire formula and neither term contains a logical symbol. A relation atom has no logical symbol in its arguments. For a negation or binary connective the leading logical symbol begins the whole formula, and any other logical symbol lies in a child formula, where induction supplies the endpoint. The same applies to a universal formula because its declaration variable is not a logical symbol.

Each indicated logical symbol begins a formula of at least two symbols, so its endpoint $j$ satisfies $i<j\le m-1$. If two endpoints were possible, the shorter formula would be a proper prefix of the longer, contrary to 10.17(iii). This proves both the existence and uniqueness required for the scope definition.
