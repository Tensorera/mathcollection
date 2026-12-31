# GTM036 · 4D

- **Statement:** [ch02-ex01-problems.tex · 4D](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

Write $H$ for the displayed symmetric distance. Zero means mutual inclusion by closedness. Taking infima over $b\in B$ in $d(a,C)\le d(a,b)+H(B,C)$ and then suprema over $a\in A$ gives one direction of the triangle estimate, and exchanging endpoints gives the other. Truncation at one preserves the triangle inequality by subadditivity and preserves all small balls.

For a Cauchy sequence choose increasing $n_k$ with all distances in the corresponding tail below $2^{-k}$. From any point in $A_{n_k}$ choose successive points in $A_{n_j}$ for $j>k$ with step below $2^{1-j}$. Summability and completeness give a limit within $2^{1-k}$ of the starting point. Let $A$ be the closure of all such limits for all starts. It is nonempty and the preceding bound controls distances from $A_{n_k}$ to $A$. Conversely each limit has distance at most $2^{-k}$ from $A_{n_k}$ by the tail bound and continuity of point-to-set distance (1-Lipschitz by triangle inequality). This persists on the closure. Thus the subsequence converges in $H$, hence so does the Cauchy sequence.
