# 1.1

**Label:** 1.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch01-s01-ex01-exercises.tex#L5)

## Solution

**(a)** Set $m=p^{n-1}$, $d=(p-1)m$, and $F(X)=(X^{pm}-1)/(X^m-1)=\sum_{j=0}^{p-1}X^{jm}$. A primitive $p^n$th root $z$ is a zero. In characteristic $p$, the numerator and denominator after translation by $1$ become $X^{pm}$ and $X^m$, respectively. Thus $F(X+1)\equiv X^d\pmod p$. Its constant term is $p$, so Eisenstein proves irreducibility.

**(b)** Put $\pi=z-1$. The discriminant of the order $\mathbb Z[z]$ is, up to sign, the norm of $F'(z)=p^nz^{-1}/(z^m-1)$. Since $N_{\mathbb Q(z^m)/\mathbb Q}(1-z^m)=p$, only $p$ could divide the index of this order. Over $\mathbb Q_p$ the translated polynomial is still Eisenstein. Hence the extension is totally ramified of degree $d$, with normalized valuation $v(\pi)=1$ and $v(p)=d$. In an expansion $\sum_{i=0}^{d-1}a_i\pi^i$ with $a_i\in\mathbb Q_p$, the nonzero terms have valuations $d v_p(a_i)+i$, distinct modulo $d$. The minimum is nonnegative exactly when every coefficient belongs to $\mathbb Z_p$. Thus the order is maximal also at $p$, proving the assertion.
