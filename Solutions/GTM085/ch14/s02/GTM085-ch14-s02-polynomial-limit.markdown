# 14.2.1 (removing the polynomial restriction)

**Label:** 14.2.1 (removing the polynomial restriction)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch14-s02-rademacher-series-convergent-in-l-2-c.tex#L8-L35)

For $f\in L^2_{\mathcal R}$ put $f_N=\sum_{|n|\leq N}\widehat f(\rho_n)\rho_n$. Parseval gives $f_N\to f$ in $L^2$, so some subsequence converges almost everywhere. Any uniform polynomial estimate $\|f_N\|_{2k}\leq C_k\|f_N\|_2$ passes to $f$ by Fatou and convergence of the $L^2$ norms.

**Source defect.** The printed polynomial estimate with $C_k=(k!)^{1/(2k)}$ is false. Equal products of coordinate signs determine multiplicities only modulo two. In particular $\rho_i^2=\rho_j^2=1$ for distinct indices. Taking $f=\rho_1+\rho_2+\rho_3$ gives $\|f\|_4^4=21>18=2\|f\|_2^4$.

A valid estimate follows by expanding $|\sum a_n\rho_n|^{2k}$. A term vanishes on integration unless every index occurs an even number of times. Each surviving tuple admits a pairing of positions with equal indices. Taking absolute values and summing over all pairings bounds the integral by $(2k-1)!!(\sum|a_n|^2)^k$, since any one pairing contributes exactly $(\sum|a_n|^2)^k$ before removing overlaps. The limiting argument above now gives $C_k=((2k-1)!!)^{1/(2k)}$. Monotonicity gives the upper bound at intermediate exponents. For $0<p<2$ interpolation of moments $p,4$ at $2$ gives $\|f\|_p\geq3^{-(2-p)/(2p)}\|f\|_2$, using the valid fourth-moment bound. For $p\geq2$ the lower bound is immediate. This proves the qualitative equivalence with corrected constants.
