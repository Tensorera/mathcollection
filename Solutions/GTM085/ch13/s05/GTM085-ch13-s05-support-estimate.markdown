# 13.5.5 (support of S_j and (13.5.6))

**Label:** 13.5.5 (support of S_j and (13.5.6))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s05-the-theorem-of-hausdorff-young.tex#L90-L142) · [Pseudomeasure pairing](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s11-pseudomeasures-and-their-applications.tex#L16-L51)

Let $S=\widehat\phi$ with $\phi\in\ell^q$, $f=\widehat\psi$ with $\psi\in\ell^1$, and $\operatorname{supp}S\subset E$. Since $\kappa_j\in\ell^1$ and $\phi$ is bounded, $S_j=\sum_n\kappa_j(n)\phi(n)e_n$ converges absolutely and uniformly. The $A$-dual pairing gives $S_j(x)=S(k_j(x-\cdot))$.

If $d(x,E)>\varepsilon_j$, the kernel in this pairing is supported away from $E$. Its smooth convolutions with sufficiently small supported approximate identities are still supported away from $E$ and converge in $A$ by dominated convergence of the absolutely summable coefficients. Therefore the pairing is zero. To include $d(x,E)=\varepsilon_j$, replace the triangular kernel by the same normalized triangular kernels of radii $r<\varepsilon_j$ tending up to $\varepsilon_j$. Their Fourier coefficients converge pointwise and, for $r\geq\varepsilon_j/2$, are dominated by $C_j/(1+n^2)$. Thus they converge in $A$, and each pairing is zero by the strict-distance argument. This proves vanishing outside the open set $E+U_j$ including its boundary.

For fixed $n$, absolute summability of $\psi$, boundedness of $\phi$ and $|\kappa_j|\leq1$ give

```math
(\psi*\phi)(n)=\lim_j\sum_k\psi(n-k)\kappa_j(k)\phi(k)=\lim_j\int e^{-inx}f(x)S_j(x)\,dm(x).
```

Since $f$ vanishes on $E$, only $D_j=(E+U_j)\setminus E$ contributes. Its Haar measure tends to zero by dominated convergence of its indicators. For $q>2$ use $1/s=1/2-1/q=c$. Parseval and Hölder give $\|S_j\|_2\leq\|\kappa_j\|_s\|\phi\|_q\leq B\varepsilon_j^{-c}\|\phi\|_q$. The integral is bounded by $C\varepsilon_j^c m(D_j)^{1/2}\|S_j\|_2$, which tends to zero. Thus $fS=0$. For $1\leq q\leq2$, inverse Hausdorff–Young gives $S\in L^{q'}$, vanishing almost everywhere off $E$, so the product vanishes directly.
