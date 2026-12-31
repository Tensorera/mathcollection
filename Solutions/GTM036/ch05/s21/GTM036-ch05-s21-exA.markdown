# GTM036 · 21A

- **Statement:** [ch05-ex06-problems.tex · 21A](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex06-problems.tex)
- **Status:** Solved

A compact set is bounded, so continuity follows by 6.2(ii). For Banach spaces a bounded ball is a neighborhood and a totally bounded image has compact closure by completeness. Conversely bounded sets lie in multiples of any neighborhood, giving the asserted equivalence.

(a) Choose a closed circled zero neighborhood $U$ with $T(U)$ contained in a compact set. On the closed kernel $N$, $I=-T$, so $N\cap U$ is closed and relatively compact by the isomorphism. Thus $N$ is locally compact and finite dimensional.

(b) If relative openness fails, take a circled zero neighborhood $W\subset U$ with $S(W)$ not a relative neighborhood. For each shrinking circled range neighborhood choose $y$ in it and in the range outside $S(W)$. Repeatedly halve until first entering $S(W)$, possible by absorption in the domain. The preceding value lies in $S(2W)\setminus S(W)$ and still in the chosen neighborhood. Hence a net $x_i\in2W$ has $Sx_i\to0$ but $x_i\notin W+N$. Pass to a subnet on which $Tx_i$ converges by compact containment. Then $Ix_i=Sx_i-Tx_i$ converges and so does $x_i$, necessarily to a kernel point by continuity. This contradicts the exclusion.

(c) For a converging net of images, late differences lie in $S(U)$ by (b). Fixing one late index lets us choose all subsequent representatives in one translate of $U$. As above their $T$ images have a converging subnet, so representatives converge along it and the proposed limit belongs to the range.
