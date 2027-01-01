# 5.9

**Label:** 5.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L73)

## Solution

For $p\equiv3\pmod4$, the imaginary quadratic field has absolute discriminant $p$, degree two and regulator one. Brauer–Siegel applies since $2/\log p\to0$. Thus $\log h\sim\frac12\log p$, and in particular $h=p^{1/2+o(1)}=o(p)$.

For $p>3$ put $i=(p+1)/2$, so $i$ is even and $\omega^{i-1}$ is the imaginary quadratic character $\chi$. By Theorem 5.12 and interpolation,

$$h=-B_{1,\chi}=L_p(0,\omega^i)\equiv L_p(1-i,\omega^i)\equiv-B_i/i\pmod p.$$

Here $\chi(p)=0$ and the second interpolation Euler factor is $1-p^{i-1}$. Since $2i\equiv1\pmod p$, we obtain $2B_i\equiv-h\pmod p$. Eventually $0<h<p$, proving $p\nmid B_i$.

The class number is odd. Indeed by Exercise 4.5 the product $(2-\chi(2))h$ equals a sum of $(p-1)/2$ signs, an odd number, and the multiplier is odd. Thus $b=(p-h)/2$ is an integer strictly between zero and $p$ for large $p$ and is the specified representative. Consequently $b/p=1/2-h/(2p)\to1/2$.
