# 16.7.2 (compactness and vanishing Fourier coefficients)

**Label:** 16.7.2 (compactness and vanishing Fourier coefficients)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L30)

Let $U:L^p\to L^q$ be compact with symbol $\phi$. The inputs $e_n$ have unit norm and $Ue_n=\phi(n)e_n$. If $|\phi(n_j)|\geq\varepsilon$ at distinct indices, then for $j\ne k$ the coefficient at $n_j$ of $Ue_{n_j}-Ue_{n_k}$ has modulus at least $\varepsilon$. Since coefficient evaluation has norm at most one on $L^q$, these outputs are uniformly separated, contradicting compactness. Hence $\phi\in c_0$.

Conversely, if $p\geq2\geq q$ and $\phi\in c_0$, truncate it to $|n|\leq N$. The resulting operators have finite rank. The norm of the remaining tail from $L^p$ to $L^q$ is at most $\sup_{|n|>N}|\phi(n)|$ by the embeddings through $L^2$ and Plancherel. Thus the truncations converge in operator norm and $U$ is compact.
