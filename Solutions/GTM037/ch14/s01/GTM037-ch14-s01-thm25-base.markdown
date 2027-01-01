# Theorem 14.25 — Spectral representations of initial functions

**Label:** Theorem 14.25 (I)–(III)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L720)

**Status:** Solved

Write $P_i$ for the distinguished unary predicate $R_i^1$.

**(I)** For addition require $\forall u\neg(P_0u\wedge P_1u)$ and $\forall u(P_2u\leftrightarrow(P_0u\vee P_1u))$. For inputs $a,b$ choose disjoint finite sets of those sizes and take their union as output. Adjoin an unused point if the union is empty. In every model with finite input sizes the disjoint union has size $a+b$.

**(II)** For successor use $\exists t(\neg P_0t\wedge\forall u(P_1u\leftrightarrow(P_0u\vee u=t)))$. A set of size $a$ together with a new point supplies a finite model. In every model the output contains exactly the input and one additional point, hence has size $a+1$.

**(III)** For projection $U_i^n$ use $\forall u(P_nu\leftrightarrow P_i u)$. Given any finite input sizes, realize the predicates on a finite domain of size at least their maximum and at least one, and copy $P_i$ as output. Conversely equality of those predicates forces the correct output size. Each sentence thus meets both conditions of 14.22.
