# Chapter IV, §2, Theorem 4 — Restriction homomorphism

**Label:** Chapter IV, §2, Theorem 4, verification of the restriction homomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex03-exercises.tex#L80) · [Theorem 4](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex03-exercises.tex#L74)

**Status:** Solved

Suppose $P/\Phi$ is the splitting field of the given family of separable polynomials and $E/\Phi$ is a Galois intermediate extension. For each $a\in E$ its minimal polynomial over $\Phi$ splits in $E$, so every $s\in G=\operatorname{Gal}(P/\Phi)$ sends $a$ into $E$. Applying this to $s^{-1}$ gives $s(E)=E$.

Restriction therefore defines a homomorphism $G\to\operatorname{Gal}(E/\Phi)$ because composition restricts to composition on the stable field $E$. Every automorphism of $E/\Phi$ fixes the coefficients of the original family. The extension theorem for isomorphisms of splitting fields extends it to $P$, since $P$ is also the splitting field of that family over $E$. Hence restriction is surjective. Its kernel is $A(E)$ by definition, so the first isomorphism theorem gives $G/A(E)\cong\operatorname{Gal}(E/\Phi)$.
