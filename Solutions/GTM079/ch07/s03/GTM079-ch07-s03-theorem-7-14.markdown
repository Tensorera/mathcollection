# Theorem 7.14

**Label:** Theorem 7.14

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L112-L164)

Give the circle total length one and use shortest-arc distance. Fix $0<\varepsilon<1/2$ and an $(n,\varepsilon)$-separated set of $q\ge2$ distinct points. List them in cyclic order $x_1,\ldots,x_q$ and put $x_{q+1}=x_1$. The $q$ consecutive arcs have disjoint interiors and cover the circle. At each time $j$, the homeomorphism $T^j$ carries these arcs to a partition into arcs, possibly reversing their order. Their lengths still sum to one.

For every $i$ there is $0\le j<n$ with $d(T^jx_i,T^jx_{i+1})>\varepsilon$. The image under $T^j$ of the corresponding consecutive arc has length at least this endpoint distance. Summing its length over all observation times therefore gives more than $\varepsilon$. Summing over the $q$ arcs and interchanging the two sums gives $q\varepsilon<n$. The case of a set of size one is harmless. Thus $s_n(\varepsilon,K)\le\max(1,n/\varepsilon)$, and $r_n(\varepsilon,K)\le s_n(\varepsilon,K)$ gives in particular the linear spanning estimate sought in the source.

At fixed resolution the normalized logarithmic growth is zero. Letting the resolution decrease to zero proves $h(T)=0$. The proof treats both orientations and does not require differentiability.
