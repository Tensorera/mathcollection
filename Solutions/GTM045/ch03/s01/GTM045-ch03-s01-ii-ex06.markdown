# II. The method of indicators. 6. The general symbolic method.

**Label:** II. The method of indicators. 6. The general symbolic method.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L106)

**Status:** Solved

Independently permute the indices uniformly and let $B_j=A_{\pi(j)}$ on the enlarged space. This makes the events exchangeable and preserves all the sums. With disjoint unordered groups of sizes $r,s$, there are $N_{rs}=\binom m{r+s}\binom{r+s}r$ choices. Thus $p_{r/s}=S_{r/s}/N_{rs}$. For $r+s\le m$, expansion of complements justifies the linear substitution on polynomials of degree at most $m$ by mapping $p^j$ to $p_{j/0}$.

**(a)** Inclusion–exclusion gives $S_{r/s}/N_{rs}=\sum_{i=0}^s(-1)^i\binom si S_{r+i/0}/\binom m{r+i}$. Line 154's upper limit $p$ and index $t$ must be $s$ and $i$. When $r+s=m$ exactly one complete assignment is realized if $R=r$ and none otherwise, so $S_{r/(m-r)}=P_{[r]}$.

**(b)** On $R=i$ there are $\binom ir\binom{m-i}s$ realized choices. Therefore $S_{r/s}=\sum_{i=r}^{m-s}\binom ir\binom{m-i}s S_{i/(m-i)}$. This is also the result of expanding the unused $m-r-s$ positions by $p+q$. In particular $S_{r/0}=S_r=\sum_{i=r}^m\binom ir P_{[i]}$.

**(c)** Dropping requirements enlarges an event, so $S_{r'/s'}/N_{r's'}\ge S_{r/s}/N_{rs}$ for $r'\le r,s'\le s$. This fixes both denominators on line 178. Setting $s=s'=0$ gives the decreasing sequence $a_r=S_r/\binom mr$.

**(d)** For a fixed set of $r$ positions, the mutually exclusive patterns with $i$ failures have combined probability $\binom ri p_{(r-i)/i}$. Summing any selection gives at most one. Multiplication by $\binom mr$ gives $\sum_i' S_{(r-i)/i}\le\binom mr$. Lines 183–186 need $\binom ri$, $r-i$ and $\binom mr$ in the corresponding places. Keeping $i=0,1$ gives $a_r+r(a_{r-1}-a_r)\le1$, exactly the second scale for $r\ge2$.

The blanket inequality substitution in lines 145–147 is false. With two exchangeable events exactly one of which occurs, $(p-1/2)^2\ge0$ maps to $0-1/2+1/4<0$. The specific inequalities above follow from inclusion or disjointness of patterns.
