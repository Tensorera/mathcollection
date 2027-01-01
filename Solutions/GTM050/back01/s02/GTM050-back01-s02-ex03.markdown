# A.2 — Exercise 3.

**Label:** 3.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/back01-s02-ex01-exercises.tex#L17)

**Status:** Partial

The following is a counting proof of the requested existence theorem. The cited Article 54 was unavailable in the permitted source material, so correspondence with the original article has not been verified.

Let $N=p-1$. For each divisor $d$ of $N$ let $A_d$ count the nonzero residues of exact multiplicative order $d$. If $A_d>0$, choose one such residue $g$. Its $d$ distinct powers exhaust the roots of $X^d-1$ in $\mathbb F_p$, because a nonzero polynomial of degree $d$ over a field has at most $d$ roots. Every element of order $d$ must therefore be one of these powers. The order of $g^k$ is $d/\gcd(d,k)$, so exactly $\phi(d)$ of the powers have order $d$. Thus $A_d$ is either zero or $\phi(d)$.

Fermat's theorem places every nonzero residue in one of these order classes, giving $\sum_{d\mid N}A_d=N$. Independently $\sum_{d\mid N}\phi(d)=N$, as one sees by grouping $1\le k\le N$ according to the denominator $d=N/\gcd(k,N)$ of the reduced fraction $k/N$. Since every $A_d\le\phi(d)$ and the two sums agree, equality holds term by term. In particular $A_N=\phi(N)>0$. Hence a primitive root exists, and the argument gives its exact multiplicity as well.
