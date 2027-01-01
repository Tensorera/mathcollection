# Chapter 2, Section 2, 2.31 The Godement Calculus.

**Label:** 2.31 The Godement Calculus.

[Source, lines 381–436](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s02-free-objects.tex#L381)

**Status:** Solved

Use the book's left-to-right notation. For a natural transformation $\tau:G_1\to G_2$, the component of $F\tau$ at $A$ is $(AF)\tau$, and the component of $\tau H$ at $B$ is $(B\tau)H$. The former is natural by applying naturality of $\tau$ to arrows $fF$, and the latter by applying $H$ to each naturality square. Pointwise composites are natural by pasting those squares.

For the four displayed rules, compare components at $A$.

1. $A((\tau G)H)=((A\tau)G)H=(A\tau)(GH)=A(\tau(GH))$ by composition of functors on arrows.
2. $A(F(G\tau))=((AF)G)\tau=(A(FG))\tau=A((FG)\tau)$ by composition on objects.
3. $A((F\tau)H)=((AF)\tau)H=A(F(\tau H))$ by the two definitions.
4. $A(F(\tau.\sigma)H)=(((AF)\tau).((AF)\sigma))H=(((AF)\tau)H).(((AF)\sigma)H)$ by preservation of composition under $H$. This is the component of $F\tau H.F\sigma H$.

Natural transformations are determined by their components, proving all four identities.
