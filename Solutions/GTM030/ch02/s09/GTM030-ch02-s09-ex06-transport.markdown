# Chapter II §9 — Exercise 6. Transport of ring operations

**Label:** 6.

[Source, line 44](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-s09-ex02-exercises.tex#L44)

**Status:** Solved

With the proposed operations, $\eta(a+b)=\eta(a)+\eta(b)$ and $\eta(ab)=\eta(a)\eta(b)$ by construction. Applying $\eta$ to the two sides of any associative, commutative-addition or distributive identity produces the corresponding equality in $A$. Injectivity then gives that equality in $B$. The additive identity is $\eta^{-1}(0)$, and the additive inverse of $a$ is $\eta^{-1}(-\eta(a))$. Thus $B$ is a ring and the given bijection is a ring isomorphism.

For the second assertion, assume first that $A$ has an identity $1$. Use the involution $\eta(a)=1-a$ on its underlying set. Pulling back addition gives $1-((1-a)+(1-b))=a+b-1$. Pulling back multiplication gives $1-(1-a)(1-b)=a+b-ab$. This proves the assertion whenever the indicated identity exists.

The phrase “any ring” needs qualification under the book's definition, which permits rings without identity. For example in $2\mathbb Z$ there is no ring identity and the displayed addition interpreted in $\mathbb Z$ gives $0\oplus0=-1\notin2\mathbb Z$. More generally, if the symbol $1$ is interpreted as some chosen $e\in A$, it is the additive zero for $a\oplus b=a+b-e$. The ring zero laws for the proposed multiplication would force $e+a-ea=e$ and $a+e-ae=e$, hence $ea=ae=a$. Thus the construction itself requires a two-sided identity.
