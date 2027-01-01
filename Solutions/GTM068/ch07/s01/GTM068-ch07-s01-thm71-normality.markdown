# Theorem 7.1(b), normality verification

**Label:** Theorem 7.1(b), normality verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s01-the-spectral-theorem-for-compact-operators-the-spaces-b-p-h-1-h-2.tex#L48) · [Statement](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s01-the-spectral-theorem-for-compact-operators-the-spaces-b-p-h-1-h-2.tex#L18)

Put $T_N=\sum_{j\le N}\lambda_jP_j$. Orthogonality of the projection ranges gives $\|(T_M-T_N)x\|^2\le\sup_{j>N}|\lambda_j|^2\|x\|^2$ for $M>N$, hence operator norm convergence to $T$. Since each projection is self-adjoint, $T_N^*=\sum_{j\le N}\bar\lambda_jP_j$ and $T_N^*T_N=T_NT_N^*=\sum_{j\le N}|\lambda_j|^2P_j$. Adjoint and multiplication are continuous in operator norm, so passage to the limit gives $T^*T=TT^*$. If all coefficients are real, $T_N^*=T_N$ and the limit is self-adjoint. The same calculation applies to a finite sum.
