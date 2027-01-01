# Theorem 5.24

**Label:** Theorem 5.24

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L144-L176)

Let $\delta$ be expansive. Choose a finite open ball cover $B_0,\ldots,B_{k-1}$ of radius $\delta/3$. Set $C_i=\overline{B_i}\setminus\bigcup_{j<i}B_j$. These are closed, have diameter at most $2\delta/3$, and cover $X$ because the first ball containing a point supplies a corresponding $C_i$. For $i<j$, a point common to $C_i,C_j$ lies in $\overline{B_i}\setminus B_i$. It cannot be interior to $C_j$ because every neighborhood meets $B_i$. To ensure the symmetric boundary assertion even for arbitrary metric balls, one may first replace each $B_i$ by $\operatorname{int}\overline{B_i}$, preserving the diameter bound and the cover. Then $\operatorname{int}C_i\subset B_i$, and the overlaps lie in both boundaries. The argument below only needs that outside the union of the boundaries of these closed sets membership is unique.

The boundary of a closed set has empty interior and is closed. Hence $D=\bigcup_i\partial C_i$ is nowhere dense and $D_\infty=\bigcup_{n\in\mathbb Z}T^nD$ is meagre. By Baire's theorem $E=X\setminus D_\infty$ is dense and invariant. Each $x\in E$ has a unique code $\psi(x)_n=i$ when $T^nx\in C_i$. Write $\Lambda=\psi(E)$ inside the bilateral $k$-symbol shift and $\Omega=\overline\Lambda$. Intertwining gives $S\Lambda=\Lambda$, hence $S\Omega=\Omega$.

By the symmetric-window statement proved in Theorem 5.23, for every $\epsilon>0$ there is $N$ such that agreement of codes on $[-N,N]$ implies $d(x,y)<\epsilon$. Thus $\psi$ is injective and its inverse is uniformly continuous on $\Lambda$. Extend the inverse to $\phi:\Omega\to X$ using completeness. Its compact image contains $E$, so it is onto. The identity $\phi S=T\phi$ extends from $\Lambda$ by continuity. This proves the assertion, with the product indices in line 147 read as all integers and the exceptional set in lines 172–176 consistently denoted by $D_\infty$.
