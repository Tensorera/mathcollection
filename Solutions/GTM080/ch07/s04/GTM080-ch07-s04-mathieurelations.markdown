# 7.4.3 — verification of the hypotheses of 7.4.2

**Label:** 7.4.3 — verification of the hypotheses of 7.4.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch07-s04-the-mathieu-groups.tex#L102-L108)

Multiply permutations from left to right, as for the book's right actions. Conjugating $\psi^2$ by $\varphi$ gives $\sigma=(4,6)(7,12)(8,11)(9,10)$, an involution moving $4$. Direct evaluation on the twelve points gives the following products, with fixed points omitted.

- $\pi_1\sigma=(1,6,4)(7,11,10)(8,12,9)$.
- $\pi_2\pi_1=(1,2,4)(7,12,11)(8,9,10)$.
- $\pi_3\pi_2=(1,2,3)(7,9,8)(10,11,12)$.
- $\sigma\pi_2=(1,2)(4,6)(7,9)(10,12)$.
- $\sigma\pi_3=(2,3)(4,6)(8,9)(10,11)$.
- $\pi_1\pi_3=(1,4)(2,3)(7,10)(8,12)$.

The first three products have cube one, and the last three have square one. Conjugating a cycle simply applies the conjugating permutation to its entries. Applied to the two generators of $Q$, this gives $(\psi^{\pi_1},\omega^{\pi_1})=(\omega,\psi)$, $(\psi^{\pi_2},\omega^{\pi_2})=(\psi^{-1},\psi\omega)$, and $(\psi^{\pi_3},\omega^{\pi_3})=(\omega^{-1},\psi^{-1})$. Thus each $\pi_i$ normalizes $Q=G_4$. All hypotheses of 7.4.2 now hold, giving 5-transitivity. The pointwise stabilizer of the first three points is $G$, sharply 2-transitive on the remaining nine points, so the action is sharply 5-transitive.
