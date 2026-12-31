# Subspace of a quotient space vs. quotient space of a subspace

**Label:** Subspace of a quotient space vs. quotient space of a subspace

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch09-s04-subspace-of-a-quotient-space-vs-quotient-space-of-a-subspace.tex#L4)

**Status:** Solved

The restricted map $f|_A:A\to f(A)$ is continuous for the subspace topology on its target. Hence that topology is contained in the quotient topology of the restriction. Equality need not hold.

Use the rectangle-to-cylinder map $(x,y)\mapsto(\cos x,\sin x,y)$ and restrict to $A=[0,2\pi)\times\{0\}$. Its image is a circular boundary component. The restriction is bijective, so the quotient topology makes this image homeomorphic to $[0,2\pi)$. The circle with the subspace topology is compact, while the half-open interval is not. For example the image of $[0,\epsilon)\times\{0\}$ for $0<\epsilon<\pi$ is open in the quotient topology but contains no full circular neighborhood of $(1,0,0)$.

The phrase on line 10 calling $A$ an edge of itself should refer to the corresponding edge of the rectangle with one endpoint removed.
