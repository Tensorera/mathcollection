# Chapter III, Lemmas 7.7 and 7.8 — General quotient embeddings

**Label:** Lemmas 7.7 and 7.8

[Embedded verification](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch03-s07-quotient-rings-and-subvarieties.tex#L116) · [Statements](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch03-s07-quotient-rings-and-subvarieties.tex#L120)

**Status:** Solved

Let $h:R\to R/P$ be the quotient homomorphism. Inverse image induces an order isomorphism from the ideals of $R/P$ to the ideals of $R$ containing $P$, with inverse $B\mapsto B/P$. Inverse image always preserves intersections. It also preserves sums here. If $h(x)=a+b$ with $a\in A,b\in B$, lift $a,b$ to $u,v\in R$. Then $x-u-v\in P$, which is contained in both preimages, so $x\in h^{-1}(A)+h^{-1}(B)$. The other inclusion follows by applying $h$.

For any ideal $A$, $h^{-1}(\sqrt A)=\sqrt{h^{-1}(A)}$ because $h(x^m)=h(x)^m$. Consequently the correspondence restricts to radical ideals and preserves their closed join $\sqrt{A+B}$ as well as intersection. In particular both asserted lattice embeddings hold.

If an intersection decomposition of $h^{-1}(A)$ exists, each factor contains $h^{-1}(A)$ and therefore $P$. It descends to a decomposition of $A$, and the correspondence reflects equality and strict containment. Thus irreducibility and irredundancy are preserved in either lattice. The unique irredundant decomposition of a closed ideal into irreducible closed ideals transfers under this correspondence. Uniqueness for arbitrary ideals would require additional hypotheses and is false in general.
