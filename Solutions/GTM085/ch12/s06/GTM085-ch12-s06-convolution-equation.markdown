# 12.6.7(3)

**Label:** 12.6.7(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s06-convolutions-of-distributions.tex#L177-L194) · [Distributional Fourier series](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s05-fourier-coefficients-and-fourier-series-of-distributions.tex#L26-L82)

Write $a_n=\widehat A(n)$ and $b_n=\widehat B(n)$. If $A*F=B$, then $b_n=a_n\widehat F(n)$. Since the coefficients of a distribution are polynomially bounded, $|b_n|\leq C(1+|n|)^m|a_n|$ for some $C,m$.

Conversely this bound forces $b_n=0$ wherever $a_n=0$. Define $d_n=b_n/a_n$ where $a_n\ne0$ and $d_n=0$ otherwise. The bound makes $d$ tempered, so it is the Fourier sequence of a distribution $G$. Then $\widehat{A*G}(n)=a_nd_n=b_n$ for every $n$, and uniqueness gives $A*G=B$. All solutions are $G+F_0$, where $\widehat F_0$ is any polynomially bounded sequence supported on $\{n:a_n=0\}$. Indeed these and only these sequences satisfy $a_n\widehat F_0(n)=0$. This covers $A=0$ as well, when solvability requires $B=0$ and every distribution is a solution.
