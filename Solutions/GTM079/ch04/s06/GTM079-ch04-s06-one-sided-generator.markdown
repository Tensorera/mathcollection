# Theorem 4.18

**Label:** Theorem 4.18

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L68-L78) · [Corollary 4.16.1](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L46-L52)

Put $\mathcal D_k=\bigvee_{i=0}^kT^{-i}\mathcal A$. These finite algebras increase to $\mathcal B$ modulo zero by the hypothesis. Consequently $H(\mathcal C\mid\mathcal D_k)\to0$ for every finite subalgebra $\mathcal C$ by Corollary 4.16.1.

A length-$n$ block of $\mathcal D_k$ is exactly a length-$(n+k)$ block of $\mathcal A$. Since $(n+k)/n\to1$, normalizing and taking limits gives $h(T,\mathcal D_k)=h(T,\mathcal A)$. By the conditional estimate, $h(T,\mathcal C)\le h(T,\mathcal A)+H(\mathcal C\mid\mathcal D_k)$. Passage to the limit yields $h(T,\mathcal C)\le h(T,\mathcal A)$. Taking suprema and using the opposite inequality from the definition proves equality.

This argument uses only nonnegative inverse-image iterates. Invertibility is unnecessary.
