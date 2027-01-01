# §7.2 Remark (16)

**Label:** §7.2 Remark (16)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L356-L358)

For $T(x)=2x$ on the Euclidean real line, both $T$ and $T^{-1}$ are Lipschitz. The length-$n$ orbit metric for $T$ is $d_n(x,y)=2^{n-1}|x-y|$. A grid in $[0,1]$ with ordinary spacing $2\varepsilon/2^{n-1}$ is $(n,\varepsilon)$-separated. For fixed $\varepsilon>0$ its logarithmic cardinality is $(n-1)\log2+O_\varepsilon(1)$. This gives entropy at least $\log2$.

Conversely any compact $K$ is contained in some bounded interval of length $L$. A grid of spacing at most $\varepsilon/2^{n-1}$ spans that interval with at most $2+L2^{n-1}/\varepsilon$ points. This gives the upper bound $\log2$ for every $K$, hence $h_d(T)=\log2$.

For $T^{-1}(x)=x/2$, the time-zero term is always the largest distance, so the orbit metric is exactly $d$. At fixed resolution each compact set has spanning cardinality bounded independently of $n$, and $h_d(T^{-1})=0$. This establishes the claimed failure of inverse invariance on noncompact spaces.
