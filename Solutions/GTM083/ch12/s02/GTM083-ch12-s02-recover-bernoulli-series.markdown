# §12.2. Measures

**Label:** Section 12.2, deduce g(T) from Theorem 12.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s02-measures.tex#L909)

## Solution

Take $d=1$, $s=k\ge0$ and $\chi=\omega^{k+1}$ in Theorem 12.2. The integrand is $a^k$, so interpolation gives

$$\int_{\mathbb Z_p^\times}a^k\,dE_c=(1-c^{k+1})(1-p^k)\frac{B_{k+1}}{k+1}.$$

To recover a measure on all of $\mathbb Z_p$, seek one whose restriction to $p\mathbb Z_p$ is its pushforward by multiplication by $p$. If its moments are $M_k$, the unit moments must be $(1-p^k)M_k$. The preceding equation therefore determines $M_k=(1-c^{k+1})B_{k+1}/(k+1)$ for $k\ge1$. Choose this same expression at zero, giving $M_0=(c-1)/2$. The zero moment of the unrestricted measure is a normalization, since restriction to units cannot detect an atom at zero.

For the power series transform $g(T)=\int(1+T)^x\,d\mu(x)$ the exponential generating function of moments is $g(e^Z-1)$. Summing the prescribed moments by the Bernoulli generating identity gives

$$g(e^Z-1)=\sum_{k\ge0}(1-c^{k+1})\frac{B_{k+1}}{(k+1)!}Z^k=\frac1{e^Z-1}-\frac c{e^{cZ}-1}.$$

Substitute $Z=\log(1+T)$ to obtain $g(T)=1/T-c/((1+T)^c-1)$. The poles cancel and the result belongs to $\mathbb Z_p[[T]]$, since $((1+T)^c-1)/(cT)$ is an integral series with constant term one for $c\in\mathbb Z_p^\times$.

Finally the root-of-unity averaging identity gives $Ug(T)=g(T)-g((1+T)^p-1)$, since exponentiation by $c$ permutes the $p$th roots of unity. Its moments are exactly $(1-p^k)M_k$ as required. Equality of all polynomial moments identifies the bounded measures on the units by Mahler's density theorem. This derives the indicated series and explains the harmless freedom to add a constant.
