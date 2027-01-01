# 6.4

**Label:** 6.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch06-s06-ex01-exercises.tex#L30)

## Solution

Write $q=p^f$, $D=(q^n-1)/(q-1)$ and $d=\operatorname{ord}(\chi_F)$. The trace characters use the same primitive $p$th root. For the trivial character all Gauss sums are one and the assertions about $R$ are immediate.

**(a)** Work first over $\mathbb Q(\zeta_d)$, where $p\nmid d$. An automorphism raising $\zeta_p$ to $\zeta_p^a$ and fixing $\zeta_d$ multiplies the numerator by $\chi_E(a)^{-1}$ and the denominator by $\chi_F(a)^{-n}$. Since $N(a)=a^n$ for $a\in\mathbb F_p^\times$, these factors agree. Thus $R\in\mathbb Q(\zeta_d)\subseteq\mathbb Q(\zeta_m)$.

**(b)** Every prime divisor of either Gauss sum lies above $p$ by the norm identity of Lemma 6.1. Fix any such prime in the common field containing the roots of unity of orders $q^n-1$ and $p$. Choose the associated Teichmüller character $\omega_E$ and its restriction $\omega_F$. Write $\chi_F=\omega_F^{-a}$ with $0\le a<q-1$. Then $\chi_E=\omega_E^{-aD}$. As $D=1+q+\cdots+q^{n-1}$, the base-$p$ digits of $aD$ are $n$ consecutive copies of the $f$ digits of $a$, with no carries. Proposition 6.13 gives $v_\pi(g(\chi_E))=n v_\pi(g(\chi_F))$, where $\pi=\zeta_p-1$. This works at every prime above $p$, so $R$ has valuation zero everywhere and is a unit.

**(c)** The norm map is surjective by cyclicity of finite-field multiplicative groups, so a nontrivial character remains nontrivial. The absolute values in the quotient are $q^{n/2}$ and $(q^{1/2})^n$. All conjugates have the same property, since conjugating the multiplicative character raises it to a power coprime to its order and changing the additive character introduces a factor of modulus one. Kronecker's theorem gives that $R$ is a root of unity.

**(d)** Let $a_0,\ldots,a_{f-1}$ be the digits above, $s=\sum a_i$, and $U=\prod a_i!$. The remark following Proposition 6.13 gives $g(\chi_F)/\pi^s\equiv U^{-1}$ and $g(\chi_E)/\pi^{ns}\equiv U^{-n}$ modulo the chosen prime. Dividing these unit congruences gives $R\equiv1$ there. The choice of prime was arbitrary.

**(e)** A root of unity reducing to one at a prime over $p$ has $p$-power order, since reduction is injective on torsion of order prime to $p$. But $\mathbb Q(\zeta_d)$ is unramified at $p$ and for odd $p$ cannot contain $\zeta_p$, which generates a ramified extension. Thus $R=1$ and $g(\chi_E)=g(\chi_F)^n$.

**(f)** If $z$ generates $E^\times$, then $N(z)=z^D$ has order $q-1$. Hence $N$ is onto, and $\chi_E^r=1$ exactly when $\chi_F^r=1$. Their orders agree.

**(g)** Choose $\chi_F$ of order $d$. For $1\le a,b<d$ with $a+b\ne d$, the product character is nontrivial. The Gauss quotient formula and (e), with the same lifting identity at two if needed, imply $J(\chi_E^a,\chi_E^b)=J(\chi_F^a,\chi_F^b)^n$. The projective counting formula of §6.1 now yields

$$\#C(E)=1+q^n-\sum_{1\le a,b<d,\ a+b\ne d}J(\chi_F^a,\chi_F^b)^n.$$

For an independent justification of the lifting identity also at two, use the signed sums of this chapter. For a monic polynomial $P$ of degree $r$ over $F$ with nonzero constant term, give it weight $w(P)=\chi_F((-1)^rP(0))\psi_F(-[X^{r-1}]P)$. The weight is multiplicative by the product and sum of roots. Summing weights over all monics of degree $r\ge2$ gives zero by summing over the next-to-leading coefficient. In degree one the sum is $-g(\chi_F)$. Hence its generating series is $1-g(\chi_F)T=\prod_P(1-w(P)T^{\deg P})^{-1}$ over monic irreducibles with nonzero constant term. The coefficient of $T^n$ in the logarithm, multiplied by $n$, is the sum of $\chi_F(Nx)\psi_F(\operatorname{Tr}x)$ over $x\in E^\times$, since each irreducible of degree dividing $n$ contributes all its roots with multiplicity accounted for by its degree. This is $-g(\chi_E)$, while the left side gives $-g(\chi_F)^n$. This proves the identity in every characteristic.

**(h)** Write the numerator over $\mathbb F_p$ as $\prod_i(1-\alpha_iT)$. Over $\mathbb F_{q^n}$ the point count is $1+q^n-\sum_i(\alpha_i^f)^n$. Comparing with (g) for all positive $n$ identifies the two multisets by the power-sum identities, or by taking formal logarithms of their generating polynomials. Thus every $\alpha_i^f$ is a Jacobi sum of the indicated type.

## Source note

Part (h) uses the reciprocal roots $\alpha_i$ of the numerator, as in the factorization in §6.1. For a literal polynomial root $r$ the conclusion is $r^{-f}=J$. Part (g) takes the character to have exact order $d$ as in (f).
