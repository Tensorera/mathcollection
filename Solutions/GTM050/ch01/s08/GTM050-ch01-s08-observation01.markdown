# 1.8 — See if you can make the same observation.

**Label:** See if you can make the same observation.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch01-s08-perfect-numbers-and-fermat-s-theorem.tex#L52-L58)

**Status:** Solved

For an odd prime $p$, multiplication by $2$ permutes the nonzero residues modulo $p$. Each cycle has length $d$, the least positive exponent with $2^d\equiv1\pmod p$, since the starting residue can be cancelled. Hence $d\mid p-1$. A prime divisor of $8191=2^{13}-1$ must have $d\mid13$ and $d\ne1$, so $d=13$ and $p\equiv1\pmod{26}$. Up to $\sqrt{8191}<91$ the candidates are $27,53,79$. The first is composite, and $8191$ leaves remainders $29$ and $54$ modulo $53$ and $79$ respectively. Thus $8191$ is prime. The phrase “least prime less than” on line 52 should refer to testing through the largest prime below the square root.
