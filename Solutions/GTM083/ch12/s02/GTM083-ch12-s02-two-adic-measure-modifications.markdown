# §12.2. Measures

**Label:** Section 12.2, modifications for p = 2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s02-measures.tex#L137)

## Solution

For odd $d$ use the cofinal system $X_n=(\mathbb Z/d2^{n+2}\mathbb Z)^\times$. The Chinese remainder theorem gives $X=(\mathbb Z/d\mathbb Z)^\times\times\mathbb Z_2^\times$. Every odd two-adic unit has a unique decomposition $x=\omega(x)\langle x\rangle$ with $\omega(x)\in\{1,-1\}$ chosen congruent to $x$ modulo four and $\langle x\rangle\in1+4\mathbb Z_2$. Hence

$$X\simeq(\mathbb Z/4d\mathbb Z)^\times\times(1+4\mathbb Z_2).$$

The principal-unit factor is topologically cyclic, and the logarithm identifies it with $4\mathbb Z_2$. At finite level it is $(1+4\mathbb Z_2)/(1+2^{n+2}\mathbb Z_2)$, of order $2^n$. The first-kind characters factor through the finite factor, and the second-kind characters through the principal-unit factor.

Put $M_n=d2^{n+2}$, choose odd $c$ prime to $d$, and take $c^{-1}$ modulo $d2^{2(n+2)}$ when the extra precision is needed. For least representatives $a,b$ modulo $M_n$ with $cb\equiv a\pmod{M_n}$, define $E_c(a)=(a-cb)/M_n+(c-1)/2$. Both terms are integers. The two lifts of each class to level $n+1$ give the identity $B_1(t/2)+B_1((t+1)/2)=B_1(t)$ for $0\le t<1$. Multiplication by $c^{-1}$ permutes the corresponding lifts, proving distribution compatibility for the difference defining $E_c$. Its integral values prove boundedness.

Thus replace $dp^{n+1}$ by $d2^{n+2}$ and $1+p\mathbb Z_p$ by $1+4\mathbb Z_2$ throughout this construction. The integrand becomes $\chi\omega^{-1}(a)\langle a\rangle^s$, where the sign character is taken modulo four. The exponential defining the last factor converges for all $s\in\mathbb Z_2$ because $v_2(\log_2\langle a\rangle)\ge2$.
