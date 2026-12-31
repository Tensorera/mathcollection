# GTM154 · Chapter 8 · W.

- **Statement:** [ch08-ex01-problems.tex · W.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch08-ex01-problems.tex)
- **Status:** Solved

Write $D$ for Hausdorff distance. Singletons embed $X$ isometrically as a closed subset since a limit of singletons has diameter at most twice its distance to each approximating singleton and is nonempty. Thus both properties descend to $X$.

(ii) For complete $X$ take a Cauchy sequence in $H$ and extract $B_n$ with $D(B_n,B_{n+1})<2^{-n}$. Consider all sequences starting at some index with $b_j\in B_j$ and $d(b_j,b_{j+1})<2^{-j}$. Each converges by completeness. Let $F$ be the closure of all such limits. Each point of $B_n$ starts such a sequence by successive choice, so lies within $2^{1-n}$ of $F$. Conversely any such sequence starting later can be extended backwards to $n$ by finitely many choices using the reverse directed bounds. Thus every limit has distance at most $2^{1-n}$ to $B_n$, and this persists under closure by 6J. Hence $F$ is nonempty, closed and bounded using $B_1$, and $D(B_n,F)\to0$. The original Cauchy sequence converges there too by the triangle inequality.

(i) Compact $X$ is complete, hence so is $H$. For a finite $\epsilon/2$ net in $X$ approximate each member by all net points within $\epsilon/2$ of it. These nonempty finite sets have Hausdorff error at most $\epsilon/2$ and only finitely many possibilities. Thus $H$ is totally bounded and compact. Empty $X$ gives empty $H$ with both properties.
