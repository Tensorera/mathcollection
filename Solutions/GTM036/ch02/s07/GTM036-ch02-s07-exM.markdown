# GTM036 · 7M

- **Statement:** [ch02-ex04-problems.tex · 7M](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex04-problems.tex)
- **Status:** Solved

Choose a subsequence $g_j$ of a Cauchy sequence with successive differences $h_j$ of root size below $2^{-j}$. For $p\ge1$ finite sums of absolute differences have uniformly bounded root by Minkowski, hence their increasing limit has finite power integral by monotone convergence. For $p<1$ the sum of absolute powers has finite integral by geometric summability, so absolute differences are also summable almost everywhere by comparison once below one. Thus $g_j$ converges almost everywhere to a measurable $g$ (set zero on the exceptional set). Fatou gives
```math
\int\vert g_j-g\vert^p\le\liminf_k\int\vert g_j-g_k\vert^p.
```
This tends to zero by Cauchyness, giving membership by linear closure and convergence of the full sequence. The invariant pseudometric suffices for nets by selecting successive terms in tails of diameter below $1/n$.

At two Hölder gives integrability and the integral pairing is Hermitian sesquilinear by integration with diagonal the squared root norm. Positive definiteness requires identifying almost everywhere equal functions, since nonzero null-supported functions otherwise have zero length. On that quotient completeness gives Hilbert structure and 7L gives the classification.
