# Chapter 17 · Theorem 17.11.

**Label:** Theorem 17.11.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L679-L715)

**Status:** Solved

Use separable targets or strongly measurable representatives, so that the normed spaces in the assertion are defined. The unrestricted raw Borel-measurability formulation inherits the linearity defect of Propositions 17.9 and 17.10.

Suppose $E$ is complete. From a Cauchy sequence choose a subsequence $\Phi_k$ with $\|\Phi_{k+1}-\Phi_k\|_p\le2^{-k}$. Lemma 17.3 applied to $g_k=\|\Phi_{k+1}-\Phi_k\|$ gives $\sum g_k<\infty$ almost everywhere. At every such point the vector sequence is Cauchy, so it converges to a vector $\Phi(x)$. Extend the limit by zero on the exceptional measurable null set. Pointwise limits are measurable, and a countable union of the separable ranges involved has separable closure in the strongly measurable case. We have $\|\Phi-\Phi_k\|\le\sum_{j\ge k}g_j$ almost everywhere, whence $\|\Phi-\Phi_k\|_p\le\sum_{j\ge k}2^{-j}$. This proves membership and convergence for all exponents, including infinity. The original Cauchy sequence has the same limit.

Conversely choose $A$ with $0<\mu(A)<\infty$ and let $(v_n)$ be Cauchy in $E$. The sequence $\chi_Av_n$ is Cauchy in $L_p(X;E)$ because its distance is the original distance multiplied by $\mu(A)^{1/p}$, with factor one at infinity. By assumed completeness let its limit be $\Phi$. Choose a subsequence with $\|\chi_Av_{n_k}-\Phi\|_p\le2^{-k}$. Lemma 17.3 applied to the scalar pointwise errors gives convergence to zero almost everywhere. At a point of $A$ outside that null set we obtain $v_{n_k}\to\Phi(x)$ in $E$, and Cauchyness gives convergence of the full sequence. This step avoids assuming completeness of $E$ during the converse, which the printed reference to the first part does not by itself justify.
