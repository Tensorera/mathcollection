# 8.3

**Label:** 8.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L23)

## Solution

**(a)** Reduce the geometric sum $(\zeta_p^a-1)/(\zeta_p-1)=1+\zeta_p+\cdots+\zeta_p^{a-1}$ modulo $\pi=\zeta_p-1$. Its value is $a$, and the prefactor reduces to one. One may choose a positive representative of $a$ modulo $p$.

**(b)** The prime above $p$ is unique and its residue field is $\mathbb F_p$, so every conjugate of $\xi_a$ has residue $a$. Their product is a rational integer congruent to $a^{(p-1)/2}$ modulo $\pi$. Since $(\pi)\cap\mathbb Z=(p)$, this is the asserted congruence modulo $p$.

**(c)** The norm of a unit is $\pm1$. Euler's criterion gives residue $-1$ for nonsquare $a$, and the signs are distinct modulo odd $p$. Thus the norm is $-1$.

**(d)** In the intended quadratic field $F=\mathbb Q(\sqrt p)$, which lies in $K=\mathbb Q(\zeta_p)^+$ for $p\equiv1\pmod4$, choose a nonsquare $a$. Then $u=N_{K/F}(\xi_a)$ is a unit of norm $-1$ to $\mathbb Q$ by transitivity. Write $u=\pm\varepsilon^j$ for a fundamental unit of $F$. Since the norm of $-1$ in a quadratic field is one, $N(\varepsilon)^j=-1$ forces $N(\varepsilon)=-1$.

## Source note

Part (d) prints $\mathbb Q(\sqrt[p]{p})$. The preceding norm argument and the reference to a single fundamental unit require $\mathbb Q(\sqrt p)$. The printed field has degree $p$ by Eisenstein and unit rank $(p-1)/2\ge2$. It has no single fundamental unit in the stated sense.
