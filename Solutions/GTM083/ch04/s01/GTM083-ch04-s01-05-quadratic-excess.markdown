# 4.5

**Label:** 4.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-s01-ex01-exercises.tex#L57)

## Solution

Write $A=\sum_{0<a<p/2}a\chi(a)$, $S=\sum_{0<a<p/2}\chi(a)$, and $c=\chi(2)$. For $p>3$ the imaginary quadratic field of discriminant $-p$ has two roots of unity. Its class number formula gives $h=-B_{1,\chi}=-p^{-1}\sum_{a=1}^{p-1}a\chi(a)$.

**(a)** Pair $a$ with $p-a$. Since $\chi(-1)=-1$, the pair contributes $(2a-p)\chi(a)$ to the full weighted sum. Thus $hp=-2A+pS$.

**(b)** The pairs $2a,p-2a$ for $0<a<p/2$ exhaust the even and odd representatives exactly once. Their contributions are $(4a-p)\chi(2a)$. Hence $hp=-4\sum_{0<a<p/2}a\chi(2a)+p\sum_{0<a<p/2}\chi(2a)=c(-4A+pS)$.

**(c)** Substituting $-2A=hp-pS$ from (a) into (b) gives $hp=c(2hp-pS)$. Since $c^2=1$, this is $S=(2-c)h$.

**(d)** The difference between the counts of residues and nonresidues in the indicated interval is $S$. Both $h$ and $2-c$ are positive. For the excluded prime $p=3$ the interval contains only the residue one, giving the same conclusion directly.

## Source note

The pairing in the hint to (b) uses $p-2a$. The overbar on $a$ in the TeX is unnecessary and should not be interpreted as modular inversion.
