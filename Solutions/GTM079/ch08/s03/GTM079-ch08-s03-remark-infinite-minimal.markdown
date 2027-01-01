# Remarks after Theorem 8.7 (1)

**Label:** Remarks after Theorem 8.7 (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L4)

We construct two versions at once. Choose positive integers $a_j$ for $j\ge1$. Use two-sided arrays with row $j$ over an alphabet of $2^{a_j}$ symbols including zero, together with compatible offsets modulo lengths $L_k$ dividing $L_{k+1}$. Offset $r_k$ places starts of level $k$ blocks at $-r_k+L_k\mathbb Z$. Shift left and add one to all offsets.

At level $k$ prescribe finite sets of blocks on rows $1,\ldots,k$ of types $0,1,\ldots,k$. Start with $L_1=1$, type zero the zero and type one all symbols. Types may overlap, so include a separate finite label track for each level recording the type throughout its block. Higher blocks include all lower tracks. In the following rules a new label is fixed by the type being constructed.

* At level $k+1$ begin every block with the same list of level $k$ blocks containing every ordered pair consecutively (concatenate the pairs). Write $p_k$ for its length in blocks. Choose $m_k>p_k$ so $e_k=p_k/m_k<2^{-k-2}$ and set $L_{k+1}=m_kL_k$.
* For an old type $j$ fill the remaining slots independently with arbitrary blocks of type $j$, putting zeros throughout the new symbol row. For the new type $k+1$ use type zero in the remaining slots and allow **every** word on the new symbol row throughout the block.

Impose all aligned block conditions simultaneously. These are closed conditions in a compact metrizable product, consistent at each finite stage by periodic repetition, and the shift is a homeomorphism of the resulting nonempty space. Every allowed block occurs by the compulsory lists. Any basic neighborhood of a point inspects finitely many tracks, offsets and positions. At a sufficiently high level its window lies in two successive blocks, and reproducing that pair at the same relative position also reproduces the specified offsets. Each next-level block contains that pair, so every orbit is dense.

Write $c_j=\prod_{k\ge j}(1-e_k)>0$, so $c_j\to1$. For $k\ge j$ the number of type $j>0$ blocks is
$$
\exp\left(L_k a_j\log 2\prod_{i=j}^{k-1}(1-e_i)\right)
$$
by independent concatenation. Type zero is unique. The different choices are visible on row $j$ alone by induction. Thus the entropy of the row factor is at least $c_j a_j\log 2$ by word growth (the normalized logarithms converge by subadditivity).

To bound ergodic entropies, let $J_k$ be the type at the origin. For any invariant probability the offset is uniform, hence the origin lies in a compulsory prefix at step $k$ with probability $e_k$. Almost surely this happens only finitely often. Outside such prefixes the type stays unchanged going up, except that zero may become the newly introduced type. Thus $J_k$ eventually stabilizes. This limit is invariant almost surely since the origin and its neighbor straddle a boundary with summable probabilities $1/L_k$. Under an ergodic law it is a single constant $j$.

Fix $r$ and observe the first $r$ symbol and label tracks and offset $r_r$ by a partition $P$. For $k\ge r$ let $W$ be the projection of the entire aligned origin block onto these tracks (excluding offsets). Then
$$
h_\mu(T,P)\le H_\mu(W\mid r_k)/L_k.
$$
Indeed condition a long name on its initial offset at cost at most $\log L_k$. It meets at most $n/L_k+2$ blocks, each having the same projected law under this conditioning as the origin block given offset zero, by shift invariance and translation to its start. This law is independent of the original offset. Divide by $n$ and pass to the limit. If $D$ is the finite track alphabet size, separating the event $J_k=j$ bounds the numerator for large $k$ by
$$
\log 2+\log\#\{\text{type }j\text{ blocks at level }k\}
+\mu(J_k\ne j)L_k\log D.
$$
Taking limits gives at most $c_j a_j\log 2$ for the rate, interpreted as zero for type zero. The observations as $r$ increases and their translates generate the Borel sets, so the same bound holds for the full entropy by the generator approximation theorem.

Take $a_j=j$. The row lower bounds give $h(T)=\infty$, while every ergodic entropy is finite. Corollary 8.6.1(i) gives ergodic probabilities $\nu_n$ with $2^n<h_{\nu_n}(T)<\infty$. The invariant mixture $\sum_{n\geq1}2^{-n}\nu_n$ has infinite entropy by the finite-tail estimate of Theorem 8.7(iv). It maximizes entropy, whereas every ergodic measure has finite entropy by the example's defining property. Thus Theorem 8.7(iii) fails without finiteness.
