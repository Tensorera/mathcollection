# Theorem 23.8. — Decidability of a direct power

**Label:** Theorem 23.8.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch23-chapter-23-generalized-products.tex#L182)

**Status:** Solved

The displayed exponent appears as $1$, while the following proof treats an arbitrary fixed index set $I$. We prove that stronger statement. Given a sentence of the power, apply the effective direct-product reduction of 23.3 to obtain an index formula $\Phi$ and finitely many factor sentences $\psi_j$. Decide each $\psi_j$ in $\mathfrak A$. Substitute Boolean one for the corresponding index variable when the answer is true and zero otherwise. This is correct because every coordinate has the same factor.

It remains to decide the resulting Boolean sentence in $\mathcal P(I)$. For finite $I$ use direct finite evaluation. For infinite $I$, the theory of infinite atomic Boolean algebras is complete by 21.34 and has an effective axiomatization by 21.33, so proof search decides it. These procedures terminate and 23.3 establishes their correctness. The literal one-factor version also follows from the canonical isomorphism with $\mathfrak A$.
