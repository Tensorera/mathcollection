# 16.10.2 (extension from trigonometric polynomials)

**Label:** 16.10.2 (extension from trigonometric polynomials)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s10-multipliers-of-weak-type-p-p.tex#L35)

Assume the displayed weak estimate on polynomials. Given $f\in L^p$, choose polynomials $f_j\to f$ in $L^p$. Put $g_j=U_\phi f_j$. For every $t>0$,

$$m\{|g_j-g_k|>t\}\leq Kt^{-p}\|f_j-f_k\|_p^p\to0.$$

Thus $g_j$ is Cauchy in measure. Completeness of convergence in measure on a finite measure space gives a measurable limit $g$, unique modulo null sets. Equivalently, choose a subsequence with summable exceptional measures for successive differences exceeding $2^{-j}$ and apply Borel–Cantelli, then use the Cauchy property to recover convergence of the full sequence.

Interleaving two input approximations gives the same limit. Taking linear combinations of approximations and using continuity of addition and scalar multiplication in measure proves linearity. This constructs the unique extension continuous from $L^p$ into convergence in measure. For $p>1$, the estimate also gives convergence in $L^1$ by the weak-space embedding, so ordinary coefficient identities pass to the limit.
