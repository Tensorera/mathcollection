# §7.3 — Spectral-radius estimate for a linear transformation

**Label:** §7.3 — Spectral-radius estimate for a linear transformation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L186)

For a linear map $L:\mathbb R^p\to\mathbb R^p$, use the Euclidean metric and induced operator norm. Each power is Lipschitz, hence uniformly continuous, and the derivative of $L^n$ everywhere is $L^n$. If $\rho(L)>0$, no power vanishes. Applying Theorems 7.15 and 7.10(i) gives $nh_d(L)\le\max(0,p\log\|L^n\|)$. Divide by $n$ and use the spectral radius formula $\|L^n\|^{1/n}\to\rho(L)$. The resulting estimate is

$h_d(L)\le p\max(0,\log\rho(L))$.

When $\rho(L)=0$ the map is nilpotent, and some $L^k$ is constant. For that map every orbit metric equals the original metric, so its entropy is zero and $kh_d(L)=0$. This also covers the one-point space directly.

The last inequality printed in line 186 drops the factor $p$. It is false for $p>1$. For example let $L=2I$ on $\mathbb R^2$. Its orbit metric is $2^{n-1}$ times the Euclidean metric. At any fixed small resolution a square grid starting at the origin in $[0,1]^2$ of spacing $2\varepsilon/2^{n-1}$ is separated and has cardinality $(1+\lfloor 2^{n-1}/(2\varepsilon)\rfloor)^2$, of order $2^{2n}$. Hence $h_d(L)\ge2\log2$, while the corrected bound gives equality. The printed bound would be only $\log2$.
