# 5.8

**Label:** 5.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L66)

## Solution

Write $h_-,h_+$ for the class numbers of $\mathbb Q(\sqrt{-m})$ and $\mathbb Q(\sqrt{3m})$, respectively. Let $w=\sqrt{3m}$, $\varepsilon=(t+uw)/2>1$ and $D$ be the positive field discriminant. The norm equation $t^2-3mu^2=\pm4$ implies $3\nmid t$ and the sign is positive. Put $x=u/t$.

Let $\chi$ be the imaginary quadratic character. Since $m\equiv1\pmod3$, $\chi(3)=-1$, and $\chi\omega$ corresponds to the real field and has conductor divisible by three. The congruence of Theorem 5.12 and the quadratic class number formulas, as in Proposition 5.38, give

$$2h_+\frac{\log_3\varepsilon}{\sqrt D}=L_3(1,\chi\omega)\equiv L_3(0,\chi\omega)=2h_-\pmod3.$$

Here $m>1$ and the congruence conditions exclude the imaginary fields having extra roots of unity. Since the conjugate of $\varepsilon$ is its inverse,

$$\frac{\log_3\varepsilon}{w}=\frac1{2w}\log_3\frac{1+xw}{1-xw}=\sum_{k\ge0}\frac{x^{2k+1}(3m)^k}{2k+1}.$$

For $k\ge2$, $v_3(2k+1)\le k-1$ because $2k+1<3^k$. Thus the terms remaining modulo three are $x+mx^3\equiv2x$. In particular the cubic logarithm term contributes even after reduction. If $m\equiv3\pmod4$, then $D=3m$ and the ratio with $\sqrt D$ is $2x\equiv-x$. Otherwise $D=12m$, and the ratio is $x$. Canceling two in the class number congruence gives $h_-\equiv\delta(u/t)h_+\pmod3$ with the stated signs.
