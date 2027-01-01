# 15.1.6

**Label:** 15.1.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L309-L311)

First omit zero from the symmetric set. It can be restored afterwards because adjoining a finite set preserves the Sidon property. For real-valued $f\in C_E$, put $u=(f+\check f)/2$ and $v=(f-\check f)/2$, where $\check f(x)=f(-x)$. Both are $E$-spectral. The coefficients of $u$ are real and even. Those of $v$ are purely imaginary and odd, so $-iv$ has real odd coefficients.

For $u$ choose even signs agreeing with the signs of the nonzero coefficients. For $-iv$ choose odd signs agreeing with its coefficients, assigning arbitrary opposite signs to unused pairs. In either case the corresponding parity-restricted approximation hypothesis gives a measure whose real Fourier part, after multiplication by the coefficient, dominates $\delta$ times its absolute value as in 15.1.5. The Fejér-sum argument there proves absolute summability for both pieces and hence for $f$. For a complex $f$ apply this reasoning to its real and imaginary parts, which remain $E$-spectral by symmetry. Criterion (c) finishes the proof.

**Source qualification.** An odd function with values restricted to $\pm1$ cannot be defined at zero. The odd test is understood on $E\setminus\{0\}$, or with zero value permitted at zero. If zero belongs to $E$, the even tests on the whole set already restrict to all even tests on the reduced set, and the odd test requires this explicit convention.
