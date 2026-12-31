# 17.2.5. Theorem. (i) Formulas (1) and (2).

**Label:** 17.2.5. Theorem. (i) Formulas (1) and (2).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L78)

**Status:** Solved

Assume the claimed polynomial representation $\phi$ and its linear inverse have been constructed. Matrix multiplication is polynomial, and the truncated binomial formula makes matrix powering polynomial in the entries and the integer exponent. Composition with $\phi$ and its linear inverse therefore gives rational polynomials for $t_i(xy)$ and $t_i(x^m)$.

Fix $i$ and put $u=a_1^{t_1(x)}\cdots a_{i-1}^{t_{i-1}(x)}$, with $v$ defined similarly for $y$. Modulo $G_{i+1}$ we have $x\equiv ua_i^{t_i(x)}$ and $y\equiv va_i^{t_i(y)}$. The image of $a_i$ is central there, so

$$xy\equiv uv a_i^{t_i(x)+t_i(y)},\qquad x^m\equiv u^m a_i^{mt_i(x)}\pmod{G_{i+1}}.$$

The first $i$ coordinates are determined by the coset modulo $G_{i+1}$. Thus $t_i(xy)=t_i(uv)+t_i(x)+t_i(y)$ and $t_i(x^m)=t_i(u^m)+mt_i(x)$. The terms $t_i(uv)$ and $t_i(u^m)$ are obtained from the polynomial formulas by setting all coordinates from $i$ onward equal to zero. They depend only on the stipulated earlier coordinates and, for powering, $m$. This gives precisely (1) and (2), including $i=1$, where the correction terms vanish.
