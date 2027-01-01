# §1.6 (i)

**Label:** §1.6 (i)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s06-the-ergodic-theorem.tex#L16-L18)

Count visits with multiplicity in time, so a periodic orbit is counted at each occurrence. The number of visits during $0\le j<n$ is $\sum_{j=0}^{n-1}\chi_E(T^jx)$. The indicator belongs to $L^1$ on the probability space. Birkhoff's pointwise ergodic theorem therefore gives the almost-everywhere limiting frequency $\mathbb E(\chi_E\mid\mathcal I)(x)$, where $\mathcal I$ is the invariant sigma-algebra modulo null sets.

If $T$ is ergodic, this conditional expectation is the constant $m(E)$. Without ergodicity the answer may depend on $x$, as the identity transformation gives frequency $\chi_E(x)$. The summand in line 18 must use the running index of the sum.
