# Theorem 8.11

**Label:** Theorem 8.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-entropy-of-affine-transformations.tex#L8-L72)

Use the affine convention $T(x)=aA(x)$ with $A$ a continuous surjective group endomorphism. The converted $a+1$, $1n$ and radius $e$ in line 8 should read $aA$, $1/n$ in the exponent coefficient, and $\varepsilon$, respectively. Surjectivity ensures that $A_*m$ is translation invariant and hence Haar, so $T$ also preserves $m$.

Induction using the homomorphism property gives $T^j(xz)=T^j(x)A^j(z)$. Left invariance of the metric therefore gives $D_n(x,\varepsilon,T)=xD_n(e,\varepsilon,A)$, where $D_n(e,\varepsilon,A)=\bigcap_{j=0}^{n-1}A^{-j}B(e;\varepsilon)$. Write $b_n(\varepsilon)$ for its positive Haar measure. All such translated balls have this same mass.

If a finite Borel partition $\xi$ has diameter less than $\varepsilon$, each nonempty $n$-name atom lies in the corresponding orbit ball of any one of its points. Its mass is at most $b_n(\varepsilon)$, so $H_m(\xi^n)\geq-\log b_n(\varepsilon)$. It follows that $h_m(T)\geq\limsup_n[-n^{-1}\log b_n(\varepsilon)]$.

Conversely the open orbit balls of radius $\varepsilon/2$ about an $(n,\varepsilon)$-separated set are disjoint. Hence $s_n(\varepsilon)b_n(\varepsilon/2)\leq1$. Taking rates and letting $\varepsilon\downarrow0$ gives

$$h(T)\leq\lim_{\varepsilon\downarrow0}\limsup_n -n^{-1}\log b_n(\varepsilon)\leq h_m(T)\leq h(T).$$

The outer limit exists by monotonicity, possibly with value $+\infty$. Its expression does not involve $a$. Taking $a=e$ proves $h_m(T)=h_m(A)=h(A)=h(T)$.
