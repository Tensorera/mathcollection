# 16.1.1 (multipliers of ℓ² and doubly infinite Toeplitz matrices)

**Label:** 16.1.1 (multipliers of ℓ² and doubly infinite Toeplitz matrices)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L18)

Use the unitary map $J:\ell^2(\mathbb Z)\to L^2(\mathbb T)$ taking $\delta_j$ to $e_j(x)=e^{ijx}$, with normalized Haar measure. A multiplier with symbol $h\in L^\infty$ has matrix entries $\langle he_j,e_i\rangle=\widehat h(i-j)$, constant on each diagonal.

Conversely, suppose a doubly infinite Toeplitz matrix defines a bounded operator $B$ on $\ell^2$. Its entries give $BS=SB$ for the bilateral shift $S\delta_j=\delta_{j+1}$, first on basis vectors and then everywhere. Thus $V=JBJ^{-1}$ commutes with multiplication by every $e_j$, including negative powers. With $h=V1$ we obtain $Vt=ht$ for every polynomial $t$. Hence $\|ht\|_2\leq\|B\|\|t\|_2$. Approximate $1_E$ in $L^2$ by polynomials and take an almost everywhere convergent subsequence. Fatou gives $\int_E|h|^2\leq\|B\|^2m(E)$ for every measurable $E$, so $\|h\|_\infty\leq\|B\|$. Density now gives $Vf=hf$ everywhere and $\|B\|=\|h\|_\infty$. Boundedness of the matrix as an operator is essential.
