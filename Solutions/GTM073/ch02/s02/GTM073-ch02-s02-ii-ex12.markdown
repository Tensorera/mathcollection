# 12.

**Label:** 12.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex02-exercises.tex#L92-L96)

(a) For the first group the elementary divisors are $2,9,5,7$. They are pairwise coprime, so the sole invariant factor is $630$.

For the second group, factor the five orders as $2\cdot13$, $2\cdot3\cdot7$, $7^2$, $2^3\cdot5^2$ and $2^3\cdot5^3$. The elementary divisors, grouped by prime, are $2,2,8,8$ and $3$ and $25,125$ and $7,49$ and $13$. To obtain invariant factors, arrange each prime's powers in increasing order, pad on the left with ones to four entries, and multiply down each column. This gives

$$2,\quad 2,\quad 8\cdot25\cdot7=1400,\quad 8\cdot3\cdot125\cdot49\cdot13=1911000.$$

The divisibility chain follows from the ordering within each prime, and the Chinese remainder theorem recovers the original elementary divisors.

(b) Write $C_d=\mathbf Z_d$, and let a tuple $(d_1,\ldots,d_r)$ denote $\bigoplus_i C_{d_i}$. For order $64=2^6$, the complete list is

- $(64)$
- $(32,2)$
- $(16,4)$
- $(16,2,2)$
- $(8,8)$
- $(8,4,2)$
- $(8,2,2,2)$
- $(4,4,4)$
- $(4,4,2,2)$
- $(4,2,2,2,2)$
- $(2,2,2,2,2,2)$.

For order $96=2^5\cdot3$, the list is

- $(32,3)$
- $(16,2,3)$
- $(8,4,3)$
- $(8,2,2,3)$
- $(4,4,2,3)$
- $(4,2,2,2,3)$
- $(2,2,2,2,2,3)$.

These lists correspond respectively to all partitions of six and five into positive integers as exponents of two. The second list additionally has the unique factor of order three.

(c) For each $1\le n\le20$ include $C_n$, with $C_1$ trivial. The following are all additional isomorphism types, in the same tuple notation.

| Order | Additional groups |
|---|---|
| 4 | $(2,2)$ |
| 8 | $(4,2)$, $(2,2,2)$ |
| 9 | $(3,3)$ |
| 12 | $(6,2)$ |
| 16 | $(8,2)$, $(4,4)$, $(4,2,2)$, $(2,2,2,2)$ |
| 18 | $(6,3)$ |
| 20 | $(10,2)$ |

Every other positive order in the specified range is squarefree or one, so it admits only the cyclic group. In every listed order, the partitions of its prime exponents give exactly the groups displayed together with the cyclic one. Uniqueness of elementary divisors shows that no two types at a given order are isomorphic.
