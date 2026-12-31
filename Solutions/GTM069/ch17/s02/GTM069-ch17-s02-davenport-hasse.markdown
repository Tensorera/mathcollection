# GTM069 — Chapter 17, §2, Davenport–Hasse distribution relation

**Label:** Davenport–Hasse distribution relation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch17-s02-the-gauss-sums-as-universal-distributions.tex#L4) · [Gross–Koblitz](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch15-s04-eigenvalues-of-the-frobenius-endomorphism-and-the-p-adic-gamma-function.tex#L124) · [Gamma distribution](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch14-s01-the-p-adic-gamma-function.tex#L153)

Use the book's negative Gauss sums, with $\tau(1)=1$. Put $Q=q-1$, $q=p^r$, $m\mid Q$, $\chi=\omega_q^{-a}$ and $\eta=\omega_q^{Q/m}$. We prove $\prod_{j=0}^{m-1}\tau(\chi\eta^j)=\chi(m)^{-m}\tau(\chi^m)\prod_{j=0}^{m-1}\tau(\eta^j)$.

Write $T(x)=\tau(\omega_q^{-Qx})$ for $Qx\in\mathbf Z$. Gross–Koblitz gives $T(x)=\pi^{(p-1)\sum_i\{p^ix\}}\prod_i\Gamma_p(\{p^ix\})$, with $0\le i<r$. Indeed for nonintegral $x$ apply the cited formula to the complementary exponent, using $\pi^{p-1}=-p$ and the digit-sum identity obtained by cyclic rotation of the $r$ digits. For integral $x$ both sides are one.

Set $x=a/Q$ and $y_i=\{mp^ix\}$ with cyclic indices. The fractions $\{p^i(x+j/m)\}$ form exactly the multiset $(y_i+j)/m$ since $p$ is prime to $m$. Their sum is $y_i+(m-1)/2$. Dividing the product of $T(x+j/m)$ by the product of $T(j/m)$ thus gives precisely the power of $\pi$ in $T(mx)$. By the gamma distribution theorem the remaining quotient after division by $T(mx)$ is $\prod_i g_m(y_i)^{-1}$, the case $m=1$ being immediate.

Put $d_i=py_{i-1}-y_i\in\{0,\ldots,p-1\}$. The positive residue representative is $R(y_i)=p-d_i$, whence $R'(y_i)=y_{i-1}-1$. Write $m=\omega_p(m)u$ with $u\in1+p\mathbf Z_p$. The principal-unit exponent in $g_m(y_i)$ is $R(y_i)-1+(p-1)R'(y_i)=y_i-y_{i-1}$, summing to zero. The root-of-unity exponent in its inverse is $1-R(y_i)\equiv d_i\pmod{p-1}$. The $d_i$ are the cyclic digits of $Qy_0$, as follows by iterating $y_i=py_{i-1}-d_i$ for $r$ steps. Hence $\sum_i d_i\equiv Qy_0\equiv ma\pmod{p-1}$. The remaining factor is $\omega_p(m)^{ma}=\chi(m)^{-m}$, proving the formula. In the pure-group quotient the untwisted product is pure by pairing inverse characters using $\tau(\nu)\tau(\nu^{-1})=\nu(-1)q$ for nontrivial $\nu$, including the quadratic case by squaring. The quadratic normalization is pure for the same reason, giving the distribution for $g_P$.
