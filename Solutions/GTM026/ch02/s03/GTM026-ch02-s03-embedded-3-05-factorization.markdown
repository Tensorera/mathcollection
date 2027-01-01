# Chapter 2, Section 3, 3.5 Structural Reflection Theorem. (2)

**Label:** 3.5 Structural Reflection Theorem. (2)

[Source, lines 66–80](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s03-objects-with-structure.tex#L66)

**Status:** Solved

Let $\Phi:\mathcal A\to\mathcal C$ be full and representative over $\mathcal K$, let $H:\mathcal A\to\mathcal C'$ be over the same base, and use the object assignment $\Gamma$ defined in the proof. Write ordinary composition. For $C_i$ choose isomorphisms $u_i:\Phi A_i\to C_i$. By construction the same base isomorphisms lift to $u_i':HA_i\to\Gamma C_i$ in $\mathcal C'$.

For an arrow $k:C_1\to C_2$, fullness gives $a:A_1\to A_2$ with $\Phi a=u_2^{-1}ku_1$. Then $u_2' H(a)(u_1')^{-1}$ is an admissible arrow $\Gamma C_1\to\Gamma C_2$ over the underlying map of $k$. It is unique by faithfulness, so it is independent of the choices. Defining $\Gamma k$ this way gives a functor since the images of identities and composites have the required underlying maps, and admissible arrows over fixed maps are unique.

For $C=\Phi A$ choose the identity isomorphism. The construction then gives $\Gamma\Phi A=HA$, and the equality on arrows follows by faithfulness. Any other factorization functor over the base must carry each $u_i$ to an isomorphism with the same underlying map from $HA_i$. Uniqueness of transported structure forces the same object $\Gamma C_i$, and faithfulness forces the same action on arrows. Thus the factorization exists uniquely.
