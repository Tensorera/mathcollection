# Theorem 15.2. — Deciding a complete recursively axiomatizable theory

**Label:** Theorem 15.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-general-theory-of-undecidability.tex#L31)

**Status:** Solved

A decidable theory is a recursive axiom set for itself. Conversely suppose $\Gamma$ is complete and recursively axiomatizable. If it is inconsistent, it consists of all sentences, whose codes are recursive. In the consistent case, first reject any input that is not a sentence code. For a sentence $\theta$, enumerate proofs from the given recursive axioms and wait for either $\theta$ or $\neg\theta$ as conclusion. Completeness guarantees termination. Consistency makes the alternatives exclusive. Accept precisely in the first case. This total algorithm decides the theory.
