# Chapter IV, §4, embedded verification of convergence on the circumference

**Label:** Chapter IV, §4, embedded verification of convergence on the circumference

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s04-newton-polygons-for-power-series.tex#L74) · [Newton polygon cases](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s04-newton-polygons-for-power-series.tex#L15)

**Status:** Solved

Assume the supremum $b$ of the slopes is finite and $|x|_p=p^b$ is attainable. The valuation of the $i$th term is $v_p(a_i)-ib$, so convergence is equivalent to these differences tending to infinity, with zero coefficients assigned infinite valuation.

For infinitely many finite edges, let the successive vertices be $(n_j,y_j)$. Each edge has slope at most $b$, so $y_{j+1}-bn_{j+1}\le y_j-bn_j$. Along the unbounded vertex indices the required differences cannot tend to infinity. If the final infinite edge contains coefficient points arbitrarily far out, their differences $v_p(a_i)-ib$ equal its fixed intercept and again fail the test.

In the remaining case the last ray has equation $y=bi+c$ and no further coefficient points on it. The vertical excesses are $v_p(a_i)-ib-c$, which tend to infinity exactly when the term valuations do. This proves the criterion. For $1+\sum_{j\ge1}p^jX^{p^j}$ the last ray is horizontal from the origin and the nonzero tail coefficients have valuations $j\to\infty$, so convergence does occur on $|x|_p=1$.
