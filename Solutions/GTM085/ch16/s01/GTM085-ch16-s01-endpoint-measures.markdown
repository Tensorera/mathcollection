# 16.1.2(5) (endpoint equalities)

**Label:** 16.1.2(5) (endpoint equalities)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L53)

Every multiplier between the indicated Banach spaces is bounded by the closed graph theorem, since convergence in each space implies convergence of every Fourier coefficient. Write $U$ for the operator. For $C$ or $L^\infty$, $Ut$ is a polynomial whenever $t$ is. The functional $t\mapsto(Ut)(0)$ has bound $\|U\|\|t\|_\infty$, because the supremum and essential supremum agree for continuous functions. Extend it by density to $C$ and represent it by a measure $\nu$. Testing on $e_n$ gives $\phi(n)=\widehat\nu(-n)$, so reflection gives the desired measure.

For $M$, use $\mu=U\delta_0$. For $L^1$, the measures with densities $UF_N$ have norms bounded by $\|U\|$, where $F_N$ are Fejér kernels. A weak-star cluster point $\mu$ exists by compactness of the dual ball of $C$. Testing against $e_{-n}$ gives $\widehat\mu(n)=\lim_N\phi(n)\widehat F_N(n)=\phi(n)$. The opposite inclusions follow from the convolution bounds for finite measures.
