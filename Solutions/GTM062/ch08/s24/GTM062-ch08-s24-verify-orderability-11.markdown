# 24.2. Formula (11).

**Label:** 24.2. Formula (11).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-the-language-of-the-predicate-calculus.tex#L50)

**Status:** Solved

For a binary relation $P$, let $B(P;x,y,z)$ be the conjunction of $P(x,x)$, $(P(x,y)\land P(y,z))\to P(x,z)$, $(P(x,y)\land P(y,x))\to x=y$, $P(x,y)\lor P(y,x)$ and $P(x,y)\to(P(xz,yz)\land P(zx,zy))$. Then the intended formula is $\exists P\,\forall x\forall y\forall z\,B(P;x,y,z)$. A witness is precisely a full order preserved by multiplication on both sides. Conversely an invariant full order supplies a witness.

The repeated conjunction symbols across lines 56–59 are redundant typesetting artifacts and should be read as single conjunctions. The formula quantifies over a binary predicate, so it is outside the specified first-order language. It is object-universal because each object quantifier is universal.
