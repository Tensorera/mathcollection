# A.2 — Exercise 2.

**Label:** 2.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/back01-s02-ex01-exercises.tex#L11)

**Status:** Solved

Put $N=p-1$. Since $\gamma$ has order $N$, the condition $(\gamma^k)^r=1$ is equivalent to $N\mid kr$. The least positive such $r$ is $N/\gcd(N,k)$. It equals $N$ exactly when $k$ is relatively prime to $N$.

For the primes below 20, trial gives the starting generators $1,2,2,3,2,2,3,2$ in increasing order of the primes. For the last two, $3^8\equiv-1\pmod{17}$ and $2^9\equiv-1$, $2^6\equiv7\pmod{19}$ exclude all proper orders dividing 16 and 18 respectively. For the others direct successive powers suffice. Raising each generator to the exponents prime to $p-1$ gives the complete table.

| $p$ | Primitive roots modulo $p$ |
|---|---|
| 2 | 1 |
| 3 | 2 |
| 5 | 2, 3 |
| 7 | 3, 5 |
| 11 | 2, 6, 7, 8 |
| 13 | 2, 6, 7, 11 |
| 17 | 3, 5, 6, 7, 10, 11, 12, 14 |
| 19 | 2, 3, 10, 13, 14, 15 |

The number in each row is $\phi(p-1)$, as the exponent criterion predicts.
