# Chapter VIII, §8, verification of the binomial congruence

**Label:** Chapter VIII, §8, verification of the binomial congruence

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch08-s08-some-relations-among-the-steenrod-squares.tex#L201)

**Status:** Solved

Modulo two, $\binom{k}{2}$ has values $0,0,1,1$ for $k\equiv0,1,2,3\pmod4$, respectively. This follows by dividing the even factor of $k(k-1)$ by two. For even $n$ only the first summand survives on the left, while for odd $n$ only the second survives.

| $n\bmod4$ | $(n+1)\binom{n+2}{2}$ | $n\binom{n+3}{2}$ | $\binom{n-1}{2}$ |
|---|---|---|---|
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 |

Thus the required equality holds in $\mathbb F_2$. The surrounding calculation displaying $Sq^{2n+1}$ on $\mathbf b_1^{n+3}$ has a degree mismatch. The coefficient $\binom{n+3}{n+1}$ and output degree $2n+4$ correspond to $Sq^{n+1}$.
