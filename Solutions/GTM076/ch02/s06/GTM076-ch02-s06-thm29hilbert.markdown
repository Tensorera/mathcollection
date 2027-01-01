# Theorem 2.9, Hilbert-function verification

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s06-regular-local-rings.tex#L112)

**Label:** Theorem 2.9, Hilbert-function verification

**Status:** Solved

Put $S=K[X_1,\ldots,X_n]$ and let the nonzero homogeneous relation $F$ have degree $e>0$. Multiplication by $F$ injects $S_{d-e}$ into $S_d$ with cokernel $(S/(F))_d$. For $d\ge e$ this gives $\psi_F(d)=\binom{d+n-1}{n-1}-\binom{d-e+n-1}{n-1}$. When $n\ge2$, the leading terms cancel and the next term is $e d^{n-2}/(n-2)!$, proving the asserted degree. Summing through degree $d$ gives growth $O(d^{n-1})$, impossible for a Hilbert–Samuel polynomial of degree $n$ with positive leading coefficient.

**Source qualification.** For $n=1$ the function is eventually zero, so the literal degree $n-2=-1$ needs a convention for the zero polynomial. The same contradiction follows because its partial sums are bounded. For $n=0$ the map is the identity on the residue field and no nonzero homogeneous relation can arise.
