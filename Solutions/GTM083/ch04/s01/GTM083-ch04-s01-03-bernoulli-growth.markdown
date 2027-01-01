# 4.3

**Label:** 4.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-s01-ex01-exercises.tex#L33)

## Solution

**(a)** The exponential generating function is $F(t)=t\sum_{a=1}^f\chi(a)e^{at}/(e^{ft}-1)$. The origin is removable. The closest possible nonzero poles are $t=\pm2\pi i/f$. At $2\pi i/f$ the character sum is the primitive Gauss sum $\tau(\chi)$ of absolute value $\sqrt f$, so this pole is genuine. The radius of convergence is $2\pi/f$. Cauchy–Hadamard gives $\limsup_n(|B_{n,\chi}|/n!)^{1/n}=f/(2\pi)$.

**(b)** Write $\chi(-1)=(-1)^\delta$, with $\delta=0$ or $1$. The completed function is $\Lambda(s,\chi)=(f/\pi)^{(s+\delta)/2}\Gamma((s+\delta)/2)L(s,\chi)$. Its functional equation has a multiplier of absolute value one. For $n\ge2$ of parity $\delta$, apply it at $1-n$ and use $L(1-n,\chi)=-B_{n,\chi}/n$ to obtain

$$\frac{|B_{n,\chi}|}{n}=(f/\pi)^{n-1/2}\frac{\Gamma((n+\delta)/2)}{|\Gamma((1-n+\delta)/2)|}|L(n,\overline\chi)|.$$

Reflection replaces the reciprocal gamma factor by $\Gamma((1+n-\delta)/2)/\pi$, since the sine has absolute value one. Duplication then makes the gamma quotient $2^{1-n}\Gamma(n)/\sqrt\pi$. Consequently

$$\frac{\sqrt f}{2}\left(\frac{2\pi}{f}\right)^n\frac{|B_{n,\chi}|}{n!}=|L(n,\overline\chi)|.$$

The right side tends to one because $|L(n,\overline\chi)-1|\le\sum_{k\ge2}k^{-n}\to0$.
