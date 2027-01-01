# 14.

**Label:** 14.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L93)

Suppose $G$ is nonabelian simple of order $n<60$. A prime-power order is impossible because a finite nontrivial $p$-group has nontrivial center. In particular $n$ has at least two distinct prime divisors. For any proper subgroup of index $d$, the coset action gives an embedding into $S_d$ by simplicity. Thus $n\mid d!$.

Let $p$ be the largest prime divisor of $n$. The number $s$ of Sylow $p$-subgroups satisfies $s>1$, $s\equiv1\pmod p$ and $s\mid n/p^{v_p(n)}$. In particular $p(p+1)\le n<60$, so $p\le7$.

If $p=7$, the complementary factor is at most eight. The only possibility for $s$ is eight, forcing $n=56$. Exercise 5.10 rules this out.

If $p=5$, the complementary factor is at most eleven and has prime divisors only two and three. The only admissible $s>1$ is six, since eleven cannot divide that factor. The complementary factor must be six, so $n=30$. Here $n_5=6$ contributes twenty-four nonidentity elements of order five. The number $n_3$ divides ten and is one modulo three, so simplicity forces $n_3=10$, contributing twenty more nonidentity elements. This exceeds the available order.

If $p=3$, write $n=2^a3^b$ with $a,b\ge1$. The number of Sylow 3-subgroups is a power of two congruent to one modulo three and exceeding one, so it is at least four. Thus $a\ge2$. The orders below sixty satisfying these restrictions are $12,24,36,48$. For $12,24,48$ the number of Sylow 2-subgroups divides three and exceeds one, so is three. This gives a subgroup of index three and an impossible embedding into $S_3$. For $36$ the number of Sylow 3-subgroups must be four, giving an impossible embedding into $S_4$ of order twenty-four.

If $p=2$ the order is a prime power, already excluded. All cases are impossible, proving the assertion.
