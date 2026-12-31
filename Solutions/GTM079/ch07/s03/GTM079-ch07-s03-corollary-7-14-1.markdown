# Corollary 7.14.1

**Label:** Corollary 7.14.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L168-L174)

Every homeomorphism of $[0,1]$ is strictly monotone, hence either fixes the endpoints or interchanges them. Each iterate is again monotone. If $x_1<\cdots<x_q$ form an $(n,\varepsilon)$-separated set, each adjacent pair has distance greater than $\varepsilon$ at some observation time. At a fixed time $j$ the ordered images, possibly reversed, satisfy $\sum_{i=1}^{q-1}|T^jx_{i+1}-T^jx_i|=|T^jx_q-T^jx_1|\le1$. Summing over $j$ yields $(q-1)\varepsilon<n$. Therefore the separated cardinality grows at most linearly and $h(T)=0$.

The source's quotient construction gives another argument. For an endpoint-fixing $S$, identifying the two endpoints induces a circle homeomorphism $R$ because $S$ and $S^{-1}$ respect the identification. In the given fine interval cover, the preimage of the arc around the joined endpoint is the union of two endpoint intervals. Every other arc pulls back to one interval. A member of a $p$-time join of the circle cover thus pulls back to a union of at most $2^p$ members of the corresponding interval join, by distributing the intersections over those unions. Hence $h(S,\alpha_n)\le\log2+h(R,\beta_n)=\log2$. The meshes of $\alpha_n$ tend to zero, giving $h(S)\le\log2$ by Theorem 7.6. Apply this with $S=T^{2q}$ and Theorem 7.10 to get $2qh(T)\le\log2$ for every $q$, again forcing zero.
