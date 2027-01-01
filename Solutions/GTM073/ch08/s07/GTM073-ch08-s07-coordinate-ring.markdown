# Coordinate ring

**Label:** Coordinate ring

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch08-s01-ss07-the-hilbert-nullstellensatz.tex#L143-L151)

For $V\subseteq F^n$ an affine $K$-variety, the evaluation map $K[x_1,\ldots,x_n]\to F^V$ sends $f$ to the function $a\mapsto f(a)$. Pointwise operations make it a $K$-algebra homomorphism. Its image is the specified ring of regular functions $\Gamma(V)$ and its kernel is $J(V)$. The first isomorphism theorem therefore gives $\Gamma(V)\cong K[x_1,\ldots,x_n]/J(V)$. The coordinate functions generate this algebra. A function whose positive power vanishes vanishes pointwise because $F$ is a field, so there are no nonzero nilpotents.

Conversely, let $B$ be a finitely generated reduced commutative unital $K$-algebra. Choosing algebra generators gives a surjection $K[x_1,\ldots,x_n]\to B$ with kernel $I$. If $f^m\in I$, the image of $f$ is nilpotent and therefore zero, so $I$ is radical. The Nullstellensatz yields $J(V(I))=I$, hence $B\cong\Gamma(V(I))$. The zero algebra corresponds to the empty variety if admitted. Polynomial maps induce homomorphisms of coordinate rings by pullback, reversing composition, so the categorical correspondence is contravariant.
