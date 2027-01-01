# 16.6.2 (Fejér truncations and (16.6.5))

**Label:** 16.6.2 (Fejér truncations and (16.6.5))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s06-banach-algebras-applied-to-multipliers.tex#L51)

The Fejér coefficients are $\widehat F_N(n)=(1-|n|/(N+1))_+$. Thus $\phi_N=\phi\widehat F_N$ is the transform of the polynomial $\sum_{|n|\leq N}\phi(n)(1-|n|/(N+1))e_n$, which belongs to $L^1$.

For any $f\in L^p$, Fourier coefficients give $U_{\phi_N}f=F_N*U_\phi f$. Positivity and normalized mass one give $\|F_N\|_1=1$, so Young's inequality yields $\|U_{\phi_N}f\|_p\leq\|\phi\|_{p,p}\|f\|_p$. Consequently $\|\phi_N\|_{p,p}\leq\|\phi\|_{p,p}$ and $\|\phi-\phi_N\|_{p,p}\leq2\|\phi\|_{p,p}$, proving (16.6.5).
