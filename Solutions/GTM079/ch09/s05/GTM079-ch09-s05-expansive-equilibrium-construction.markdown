# §9.5 Equilibrium states for expansive homeomorphisms

**Label:** §9.5 Equilibrium states for expansive homeomorphisms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L28)

Theorem 8.2 gives upper semicontinuity of the entropy map for expansive homeomorphisms. Theorem 9.13(iv) then gives an equilibrium state for every continuous potential.

For the constructive argument fix an expansive constant $\delta$ and $0<r<\delta/4$. Choose $(n,r)$-separated sets $E_n$ with $Z_n=\sum_{x\in E_n}e^{S_nf(x)}\geq P_n(T,f,r)/2$. Form the atomic probabilities

$$\mu_n=\frac1{nZ_n}\sum_{x\in E_n}e^{S_nf(x)}\sum_{j=0}^{n-1}\delta_{T^jx}.$$

Take a weak limit along a subsequence realizing the upper logarithmic rate of $Z_n$. The block argument of Theorem 9.10 proves invariance and $h_\mu(T)+\int f\,d\mu\geq P(T,f,r)$. Theorem 9.6(ii) makes the latter equal to $P(T,f)$, and the variational upper bound forces equality.
