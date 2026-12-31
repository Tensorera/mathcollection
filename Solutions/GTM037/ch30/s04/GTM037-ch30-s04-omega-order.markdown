# Theory of Types — Characterizing the natural-number order

**Label:** Theory of Types — the sentence characterizing (ω, <)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L72)

**Status:** Solved

Write $L(x)$ for $\neg\exists y(y<x)$ and $S(x,y)$ for $x<y\land\neg\exists z(x<z\land z<y)$. Let $D$ be the conjunction of irreflexivity, transitivity and $\forall xy(x=y\lor x<y\lor y<x)$. A sentence is

$$D\land\exists a\bigl(L(a)\land\forall x\exists y S(x,y)\land\forall P((P(a)\land\forall xy((P(x)\land S(x,y))\to P(y)))\to\forall xP(x))\bigr),$$

where $P$ has type $(o)$ and the other variables have type $o$. In a linear order immediate successors are unique. Starting at $a$, iterate this successor to obtain a strictly increasing sequence. Its range is among the subsets quantified over and satisfies the induction premise. Consequently it is the entire order, giving the required isomorphism. Conversely the least natural number and ordinary induction verify the sentence in $\omega$.
