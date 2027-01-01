# Theorem 4.5

**Label:** Theorem 4.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L188-L192) · [Theorem 4.3](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L44-L68)

Conditional entropy is unchanged under replacement of either finite algebra by an equal algebra modulo zero. Therefore $d(\mathcal A,\mathcal C)=H(\mathcal A\mid\mathcal C)+H(\mathcal C\mid\mathcal A)$ is well-defined on the quotient. It is finite, symmetric and nonnegative. By Theorem 4.4(i), it vanishes exactly when both inclusions modulo zero hold, which is equality in the quotient.

For a third finite algebra $\mathcal D$, refinement monotonicity, the chain rule and conditioning monotonicity give

```math
H(\mathcal A\mid\mathcal D)\le H(\mathcal A\vee\mathcal C\mid\mathcal D)=H(\mathcal C\mid\mathcal D)+H(\mathcal A\mid\mathcal C\vee\mathcal D)\le H(\mathcal C\mid\mathcal D)+H(\mathcal A\mid\mathcal C).
```

Interchanging $\mathcal A$ and $\mathcal D$ gives the reverse-direction estimate. Adding the two proves $d(\mathcal A,\mathcal D)\le d(\mathcal A,\mathcal C)+d(\mathcal C,\mathcal D)$. This proves all metric axioms.

For finite partitions define $d(\xi,\eta)=d(\mathcal A(\xi),\mathcal A(\eta))$. The finite partition–algebra correspondence identifies partitions modulo zero with these algebra classes, so the same proof establishes the partition version requested at line 190.
