# 8.12

**Label:** 8.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L117)

## Solution

**(a)** For nontrivial $\omega^{-i}$, reduction modulo $\pi=\zeta_p-1$ gives $\tau(\omega^{-i})\equiv\sum_{a=1}^{p-1}\omega^{-i}(a)=0$. The opposite character has the same property, and the Gauss product identity gives $\tau(\omega^{-i})\tau(\omega^i)=\omega^i(-1)p$. Both valuations are positive and sum to one.

**(b)** Reduce $i$ modulo $p-1$ to an even integer between two and $p-3$. Put $v=v_p(\tau(\omega^{-i}))$ and $r=v_p(L_p(1,\omega^i))$. By Corollary 5.30 the latter is finite, and it is an integer since the character values lie in $\mathbb Q_p$. Choose $N>r+1$. The proof of Proposition 8.12 before its appeal to Proposition 6.13 gives

$$\log_p E_i^{(N)}\equiv-(\omega^i(g)-1)\tau(\omega^{-i})L_p(1,\omega^i)\pmod{p^N}.$$

The first factor is a unit, so the valuation on the left is $r+v<N$, which is nonintegral by (a). Choose the rational Teichmüller lift $a$ of the residue of $E_i^{(N)}$. Its logarithm vanishes. The quotient by $a$ lies in $1+\pi^2\mathcal O$ by reality, so $v_p(E_i^{(N)}-a)=r+v$. Approximating $a$ by an integer to higher precision gives an expansion with leading $\lambda$-exponent $c=(p-1)(r+v)/2$. Proposition 8.20 applies since $N>2c/(p-1)$ and gives $c\equiv i/2\pmod{(p-1)/2}$. Thus $v\equiv i/(p-1)\pmod1$.

**(c)** Both $v$ and $i/(p-1)$ lie strictly between zero and one, so the congruence is equality. No valuation formula from Proposition 6.13 was used.
