# 7.10 — Ambiguous classes in the half-integral real case

**Label:** Embedded verification for D > 0, D ≡ 1 mod 4

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch07-s10-ambiguous-divisors.tex#L42)

**Status:** Solved

Put $s=\sqrt D$ and use $R_i=2r_i$, an odd integer. The cyclic relations become $4a_ia_{i+1}=R_i^2-D$ and $R_{i+1}\equiv-R_i\pmod{2|a_{i+1}|}$. For reduced divisors $|R_i|<s$ and each $R_i$ is the largest permitted odd numerator below $s$. In particular the signed norms alternate.

Conjugating reverses a cyclic step. Indeed if the divisor of $(R_i-s)/2$ is $A_i\bar A_{i+1}$, the same element has divisor $\bar A_{i+1}A_i$. Its numerator is admissible at $\bar A_{i+1}$. The reduction inequality $|R_{i+1}-2|a_{i+1}||<s$ together with maximality at $A_{i+1}$ identifies the reverse centered choice. More explicitly the reduced inequalities give $R_i+2|a_{i+1}|>s$, because $2|a_{i+1}|=(D-R_i^2)/(2|a_i|)$ and $s+R_i>2|a_i|$. Thus $R_i$ is already maximal for the reverse step.

If $A_0\sim\bar A_0$, the equal-period theorem places $\bar A_0=A_j$ in its period. Conjugate norms are equal, so $j=2k$ is even. Reversal gives $A_i=\bar A_{j-i}$ and hence $A_k=\bar A_k$. Because $A_k$ divides both $(R_k-s)/2$ and $(R_k+s)/2$, it divides their difference $s$. Its finite factors therefore lie among the ramified primes dividing $D$, each once. The possible sign divisor is allowed in the real case. Conversely every product of these self-conjugate factors represents an ambiguous class. This proves the required modification.
