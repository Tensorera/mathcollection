# 8.1

**Label:** 8.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L5)

## Solution

Choose an irregular even index $i$ using Theorem 5.34. Then $L_p(1,\omega^i)\equiv-B_i/i\equiv0\pmod p$. The congruence in the proof of Proposition 8.12 with $N=1$ gives $\log_p E_i\equiv0\pmod p$.

Let $\pi=\zeta_p-1$. Since $E_i$ is real, choose a rational integer $a$ prime to $p$ with $E_i\equiv a\pmod{\pi^2}$, using the real uniformizer $\lambda=(1-\zeta_p)(1-\zeta_p^{-1})$. Exercise 5.15 gives $\log_p a\in p\mathbb Z_p$. Thus $\log_p(E_i/a)\in p\mathcal O$. On $1+\pi^2\mathcal O$ the logarithm preserves the valuation of the difference from one, by its convergent series. Consequently $E_i\equiv a\pmod p$.

Theorem 8.14 and $p\nmid h^+$ imply that $E_i$ is not a $p$th power of a real unit. If $E_i=v^p$ in the full field, then $v$ is a unit and $E_i^2=(v\bar v)^p$ in the real field. Since $2$ is coprime to $p$, this would make $E_i$ a real $p$th power as well, a contradiction.
