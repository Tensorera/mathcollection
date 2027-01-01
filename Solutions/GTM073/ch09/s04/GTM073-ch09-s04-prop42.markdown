# Proposition 4.2.

**Label:** Proposition 4.2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch09-s01-ss04-the-prime-radical-prime-and-semiprime-rings.tex#L31-L55)

Every nilpotent ideal lies in every prime ideal, by iterating the prime-ideal condition on its powers. Thus a semiprime ring has no nonzero nilpotent ideals.

Conversely suppose there are no such ideals. Both annihilators of $R$ are square-zero ideals and hence vanish. For $b\ne0$ this implies $RbR\ne0$, since otherwise $Rb$ annihilates $R$ and then $Rb=0$. If $bRb=0$, the ideal $RbR$ would have square zero. Thus starting with any $a_0\ne0$, choose recursively $0\ne a_{i+1}\in a_iRa_i$. Among ideals avoiding $S=\{a_i:i\ge0\}$ choose a maximal $K$ by Zorn's lemma. The zero ideal is admissible and a union of a chain is an ideal still avoiding $S$.

If ideals $A,B$ are both outside $K$ in the sense of noncontainment, $A+K$ and $B+K$ meet $S$. Every subsequent term after one in an ideal remains in it, so some $a_m$ belongs to both sums. Then $a_{m+1}\in(A+K)(B+K)\subseteq AB+K$, forcing $AB\not\subseteq K$. Hence $K$ is prime and misses $a_0$. Every nonzero element is excluded from some prime ideal, proving $P(R)=0$.
