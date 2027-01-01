# §49 The Zeta Function of $k(\sqrt{d})$ and the Existence of Primes with Prescribed Quadratic Residue Characters

**Label:** §49, verification following (143)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch07-s49-the-zeta-function-of-k-sqrtd-and-the-existence-of-primes-with-prescribed.tex#L81-L115)

Let $a=\prod_i a_i$ and let $p$ be an odd prime not dividing $a$. For each $i$, put $\epsilon_i=(a_i/p)$. Then $\epsilon_i,c_i\in\{1,-1\}$, so $1+c_i\epsilon_i$ equals $2$ when $\epsilon_i=c_i$ and $0$ otherwise. Multiplication shows that the coefficient of $p^{-s}$ in (143) is precisely $2^r$ if all conditions (141) hold and zero otherwise.

For an odd prime dividing $a$, at least one symbol is zero, contributing a factor $1$. The remaining factors belong to $\{0,1,2\}$, so the coefficient lies between $0$ and $2^r$. Only finitely many primes divide $a$, and their total contribution stays bounded as $s\downarrow1$.

Consequently $\varphi(s)=2^r\sum_{p\text{ satisfying (141)}}p^{-s}+O(1)$, with the sum restricted to odd primes. If the prescribed primes were finite, this would remain bounded near $1$, contradicting the divergence established in the text.
