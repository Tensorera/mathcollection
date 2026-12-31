# §7.3 — The greedy expansion of 1 in base β

**Label:** §7.3 — The greedy expansion of 1 in base β

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L86-L90)

Let $\beta>1$ be nonintegral, $k=\lfloor\beta\rfloor+1$ and $r_0=1$. Define $a_j=\lfloor\beta r_{j-1}\rfloor$ and $r_j=\beta r_{j-1}-a_j$. Then $0\le r_j<1$ for $j\ge1$ and $0\le a_j\le k-1$. Iteration gives $1=\sum_{j=1}^na_j\beta^{-j}+\beta^{-n}r_n$. Hence the infinite series equals one, and substitution of the remainder formula recovers the digit recursion in line 90. A terminating expansion is continued with zeros.

For initial remainders $u<v$ in $[0,1]$ the greedy digit sequence of $u$ precedes that of $v$ lexicographically. At each step where the digits agree, the remainders retain their strict order since both are multiplied by $\beta$ and the same digit is subtracted. At the first disagreement the smaller remainder produces the smaller digit. Equality of all digits would give $u=v$ by the convergent series formula. The digit tail $T^na$ is the greedy expansion of $r_n$. For $n\ge1$, $r_n<1$, so $T^na<a$, and at $n=0$ equality holds. The sequence-space indices and series in the source are infinite.
