# 9.3

**Label:** 9.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch09-s03-ex01-exercises.tex#L35)

## Solution

Fix $P\mid p$ and work in $K_P$. Write $a=v_P(\pi)$ and $v_P(p)=(p-1)a$. Then the local exponents of $p\pi$ and $p\pi\mathcal P$ are $pa$ and $pa+1$. By approximation, independent solutions at the finitely many $P\mid p$ can be combined into a single global solution to the stated congruences.

**(a)** If the prime splits completely then $\alpha$ has a local $p$th root, giving solutions to every prescribed precision. Conversely suppose $x^p\equiv\alpha\pmod{P^{pa+1}}$. The element $x$ is a unit. Form the monic polynomial

$$G(Y)=\frac{(1+\pi Y)^p-\alpha/x^p}{\pi^p}.$$

Its coefficients are integral, since the nonleading binomial coefficients are divisible by $p$. Its reduction is $Y^p-Y$ because the constant term vanishes and $p/\pi^{p-1}\equiv-1\pmod\pi$, obtained by expanding $(1+\pi)^p=1$. The simple root zero lifts by Hensel's lemma. Thus $x(1+\pi Y)$ gives a local root of $\alpha$. All roots are then local since $K$ contains $\zeta_p$, proving complete splitting.

**(b)** If the congruence holds modulo $P^{pa}$, the same polynomial reduces to $Y^p-Y+b$ for some residue $b$. Its derivative is $-1$. All roots lift in an unramified extension by passing to a residue splitting field. Thus the extension is unramified at $P$. Conversely, if no such congruence exists, the largest achievable exponent is $c<pa$. Exercise 9.2 excludes the inert case, and splitting would contradict the absence of arbitrarily good approximations. Therefore it must ramify. This proves the equivalence at all primes over $p$.

**(c)** By Exercise 9.1 an everywhere unramified radical extension forces $(\alpha)=I^p$, and (b) forces primarity. Conversely that ideal condition gives unramifiedness at every finite prime away from $p$, and primarity handles the remaining finite primes. For odd $p$, the presence of $\zeta_p$ excludes real places. At $p=2$ a real place ramifies exactly when the image of $\alpha$ there is negative, accounting for the indicated exception.
