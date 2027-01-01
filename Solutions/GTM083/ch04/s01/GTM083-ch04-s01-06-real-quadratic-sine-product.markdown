# 4.6

**Label:** 4.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-s01-ex01-exercises.tex#L74)

## Solution

**(a)** Since $p\equiv1\pmod4$, the quadratic character is even. The complete character sum is zero and equals twice its sum over $0<a<p/2$, by pairing $a,p-a$. Thus the two counts agree.

**(b)** The real quadratic class number formula gives $\sqrt p\,L(1,\chi)=2h\log\varepsilon$. To express the left side, take $0<r<1$. Expanding the logarithm and using the quadratic Gauss sum $\sum_a\chi(a)\zeta_p^{am}=\sqrt p\,\chi(m)$ gives

$$-\sum_{a=1}^{p-1}\chi(a)\log|1-r\zeta_p^a|=\sqrt p\sum_{m\ge1}\frac{\chi(m)r^m}{m}.$$

The finite sum is continuous at $r=1$, and Abel's theorem gives the limit $\sqrt p\,L(1,\chi)$ on the right. Exponentiation yields $\varepsilon^{2h}=\prod_{a=1}^{p-1}|1-\zeta_p^a|^{-\chi(a)}$. Each pair $a,p-a$ has equal exponents and conjugate factors, so the absolute values may be removed from the full product. This proves the first identity.

Taking the positive square root after pairing gives $\varepsilon^h=\prod_{0<a<p/2}(2\sin(\pi a/p))^{-\chi(a)}$. The powers of two cancel by (a), leaving the product of the sines for nonresidues divided by that for residues, as claimed.
