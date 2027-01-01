# 16.7.5(1) (the L¹ to L¹ extension theorem)

**Label:** 16.7.5(1) (the L¹ to L¹ extension theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L68)

Assume $\phi$ is of type $(L^1,L^1;S)$. The quotient map $L^1\to L^1/I$ associated with (16.7.1) is bounded by the closed graph theorem, since its coordinate evaluations on $S$ are continuous. Let its norm be $C$. For each Fejér kernel $F_N$ choose a representative $g_N$ with $\|g_N\|_1\leq C+1/(N+1)$ and $\widehat g_N(n)=\phi(n)\widehat F_N(n)$ for $n\in S$.

The measures $g_N\,dm$ have a weak-star convergent subsequence with limit $\mu\in M$. Testing at any $n\in S$ gives $\widehat\mu(n)=\phi(n)$ because $\widehat F_N(n)\to1$. Thus $\phi$ extends to the ordinary multiplier $\widehat\mu$. Moreover $\|\mu\|_M\leq C$. Conversely any such measure gives representatives $g=\mu*f\in L^1$ by Young's inequality and the Fourier product identity. This proves both implications.
