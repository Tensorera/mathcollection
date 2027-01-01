# 7.8

**Label:** 7.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L90)

## Solution

Put $m=p-1$. The set $R'$ contains one representative of each pair $\{u,-u\}$ of $m$th roots of unity. Its rational span therefore contains all powers of a primitive $m$th root and equals the cyclotomic field of degree $\phi(m)$. Since $|R'|=m/2$, independence is equivalent to $\phi(m)=m/2$.

The product formula $\phi(m)/m=\prod_{\ell\mid m}(1-1/\ell)$ already includes a factor $1/2$. Equality holds exactly when $m$ has no odd prime divisor, that is, $m=2^a$. If $a=2^rb$ with odd $b>1$, then $2^a+1$ is divisible by $2^{2^r}+1$ and is larger than that divisor. Primality forces $b=1$. Hence $p=2^{2^r}+1$ is a Fermat prime, and the converse follows immediately.
