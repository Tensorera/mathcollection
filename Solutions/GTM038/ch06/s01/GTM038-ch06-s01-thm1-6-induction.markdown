# Theorem 1.6, proof 1.

**Label:** Theorem 1.6, proof 1.

[Source](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch06-s01-flabby-cohomology.tex#L218)

**Status:** Solved

Write $Q(S)=W_0(S)/S$ using the natural injection. Given a short exact sequence of sheaves, apply the exact functor $W_0$ of Theorem 1.4. The original sequence maps naturally to the resulting short exact sequence, and all three vertical maps are injective. The snake lemma therefore gives the short exact sequence of their cokernels $0\to Q(S')\to Q(S)\to Q(S'')\to0$.

Consequently $Q$ is an exact functor. Iterating gives exactness of every $Q^\ell$, including $Q^0=\mathrm{id}$. The canonical resolution has $W_\ell(S)=W_0(Q^\ell(S))$. As a composite of exact functors this preserves the short exact sequence in every degree. Naturality of the quotient and inclusion maps makes the resulting maps commute with the resolution differentials.
