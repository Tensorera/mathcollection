# 8.8

**Label:** 8.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L72)

## Solution

The three odd primes $q,r,s$ give three independent quadratic characters by the Chinese remainder theorem. Their products form a three-dimensional vector space over $\mathbb F_2$. Evaluating at $-1$ and $p$ gives a homomorphism to $\{\pm1\}^2$, so the kernel has dimension at least one. A nonidentity member is even and has $\chi(p)=1$. Its conductor divides $qrs$, so it occurs in Corollary 8.8 for $n$, where the factor $1-\chi(p)$ vanishes. The index is infinite.

For $n=231$ an even character taking value one at a prime $t\mid n$ must have conductor dividing $n/t$ and be trivial on both $t$ and $-1$ modulo $n/t$. We check that these two elements generate the entire unit group in each case.

* Modulo 77, three has orders six and five modulo seven and eleven. Its order is 30, half of 60, and $-1$ is outside its subgroup since the order modulo eleven is odd.
* Modulo 33, seven has orders one and ten modulo three and eleven. Its order is ten, half of 20, and its powers are one modulo three, excluding $-1$.
* Modulo 21, eleven has orders two and three modulo three and seven. Its order is six, half of 12, and its powers modulo seven cannot include $-1$.

Thus no nontrivial even character produces a zero factor. Corollary 8.8 gives finite index.
