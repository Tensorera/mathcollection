# A.2 — Exercise 3.

**Label:** 3.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/back01-s02-ex01-exercises.tex#L17)

**Status:** Solved

Gauss's idea in [Article 54](https://en.wikisource.org/wiki/Translation:Disquisitiones_Arithmeticae/Third_Section#Article_54) is to count how many residues each possible order can accommodate. The upper bounds together leave just enough room for all the nonzero residues, so every bound must be attained.

Let $p$ be prime and put $N=p-1$. For each divisor $d$ of $N$ let $A_d$ count the nonzero residues of exact multiplicative order $d$. For the bound from Article 53, if $A_d>0$, choose one such residue $g$. Its powers $g^1,\ldots,g^d$ are distinct, since equality of two would give a positive exponent less than $d$ with power $1$. These $d$ powers exhaust the roots of $X^d-1$ in $\mathbb F_p$, because a nonzero polynomial of degree $d$ over a field has at most $d$ roots. Every element of order $d$ must therefore be one of these powers. Since $(g^k)^m=1$ exactly when $d\mid km$, equivalently $d/\gcd(d,k)\mid m$, the order of $g^k$ is $d/\gcd(d,k)$, so exactly $\phi(d)$ of the powers have order $d$. Thus $A_d$ is either zero or $\phi(d)$.

By Fermat's little theorem each nonzero residue $a$ satisfies $a^N=1$ in $\mathbb F_p$. Its order divides $N$, since a nonzero remainder on division by the order would give a smaller positive exponent with power $1$. Thus $\sum_{d\mid N}A_d=N$. Independently, Article 40 gives $\sum_{d\mid N}\phi(d)=N$, as one sees by grouping $1\le k\le N$ according to the denominator $d=N/\gcd(k,N)$ of the reduced fraction $k/N$.

Explicitly, the integers $k$ contributing to denominator $d$ are exactly $(N/d)j$ with $1\le j\le d$ and $\gcd(j,d)=1$. Thus the count uses only integers and presupposes no generator.

Thus the nonnegative differences $\phi(d)-A_d$ sum to $N-N=0$. Each must vanish, which proves the conclusion of Article 54 for every divisor. Taking $d=N$ as in Article 55 gives $A_N=\phi(N)>0$, since $1$ is coprime to $N$. Any residue of order $N$ generates all $N$ nonzero residues and is therefore a primitive root. This includes $p=2$, for which $1$ has order $1$.
