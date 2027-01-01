# Proposition 6.8.

**Label:** Proposition 6.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch03-s01-ss06-factorization-in-polynomial-rings.tex#L121-L125)

Clearing denominators gives $\sum_{i=0}^n a_i c^i d^{n-i}=0$. For $n\ge1$, isolating the first term shows $c\mid a_0d^n$. Isolating the last gives $-a_nc^n=d\sum_{i=0}^{n-1}a_i c^i d^{n-i-1}$, where the source omitted the coefficients $a_i$. Since $c,d$ are relatively prime, no prime factor of either occurs in the other. Unique factorization therefore gives $c\mid a_0$ and $d\mid a_n$ with full multiplicities. If $c=0$, then $a_0=0$ and $d$ is a unit, so the assertions still hold. For $n=0$ the root condition forces $a_0=0$.
