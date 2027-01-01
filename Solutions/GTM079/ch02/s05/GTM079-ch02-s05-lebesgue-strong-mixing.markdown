# Theorem 2.12

**Label:** Theorem 2.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s05-spectral-isomorphism.tex#L95-L114) · [Definition 2.9](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s05-spectral-isomorphism.tex#L58-L69)

Put $U=U_T$ and write the orthonormal basis as $1$ and $e_{j,k}=U^kf_j$. Then $\langle U^ne_{j,k},e_{r,s}\rangle$ is one precisely when $j=r$ and $n+k=s$, and is zero otherwise. For fixed basis vectors it therefore tends to zero. Correlations with the constant vector give precisely the product of the means. Finite linearity proves the required limit on the span of the basis.

For arbitrary $f,g$ and finite-span approximants $u,v$, the error in the correlation is at most $\|f-u\|_2\|g\|_2+\|u\|_2\|g-v\|_2$, uniformly in $n$ by the isometry property. The error in the product of means has the same bound by Cauchy–Schwarz. Letting the approximants tend to $f,g$ proves $\langle U^nf,g\rangle\to\langle f,1\rangle\langle1,g\rangle$. This estimate also verifies closedness of the two subspaces used in the source proof. Choosing indicators gives strong mixing.
