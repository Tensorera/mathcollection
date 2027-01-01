# 8.

**Label:** 8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex07-exercises.tex#L57-L63)

(a) The defining relation $bab^{-1}=a^{-1}$ gives $[a,b]=aba^{-1}b^{-1}=a^2$. Thus $\langle a^2\rangle\le D_n'$. Conversely $\langle a^2\rangle$ is normal because conjugation by $b$ inverts $a^2$ and conjugation by $a$ fixes it. In the quotient the image of $a$ equals its inverse, so the two generator images commute. Hence $D_n'=\langle a^2\rangle$.

(b) When $n$ is odd, $a^2$ has order $n$, giving $D_n'\cong\mathbf Z_n$. The source's $D_{n'}$ at line 59 is a misplaced prime and should read $D_n'$.

(c) When $n=2m$, $a^2$ has order $m$, so $D_n'\cong\mathbf Z_m$.

(d) If $n$ is a power of two, $|D_n|=2n$ is a power of two, and Theorem 7.2 gives nilpotence. Conversely the lower central series satisfies $\gamma_i(D_n)=\langle a^{2^{i-1}}\rangle$ for $i\ge2$. The base case is (a). For the induction, rotations commute with $a^k$, while every reflection inverts it, so commutators with rotations vanish and commutators with reflections are $a^{2k}$. Thus each step doubles the exponent. This series reaches the identity exactly when $n$ divides a power of two. Exercise 4 proves the desired equivalence.
