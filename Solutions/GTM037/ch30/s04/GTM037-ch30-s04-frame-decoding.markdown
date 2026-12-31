# Theorem 30.9 — Decoding a frame from membership relations

**Label:** Theorem 30.9. — verification that G is a frame

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L247)

**Status:** Solved

For each type let $D_\tau=T^{\tau B}$ and define $f^\tau$ as in the source. Nonemptiness gives $D_o\ne\varnothing$ and $G^o=D_o$. Suppose all immediate constituent maps are injective. Typing of $S^\tau$ puts every tuple in $f^\tau(y)$ in $\prod_i G^{\sigma_i}$. If $f^\tau(y)=f^\tau(z)$, a tuple in the section of $y$ has the same coordinate images as a tuple in the section of $z$. Coordinatewise injectivity makes the tuples identical. The reverse inclusion follows symmetrically, so typed extensionality implies $y=z$. Induction establishes injectivity at every type.

Each range $G^\tau$ is nonempty and consists of relations on the required product. For a constant $R_i$ choose the typed representing code $r_i\in D_\tau$ with section $R_i^B$. Its image $f^\tau(r_i)$ is exactly the relation defined at line 242 and belongs to $G^\tau$. Thus (16), (18) and (20) hold. In the restricted language there are no further operation requirements. The representation witness must be typed, as an untyped empty section need not have an image under $f^\tau$.
