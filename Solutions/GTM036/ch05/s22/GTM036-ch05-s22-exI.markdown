# GTM036 · 22I

- **Statement:** [ch05-ex07-problems.tex · 22I](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex07-problems.tex)
- **Status:** Solved

(a) The printed weights need not increase at a row transition, for example at $(2,1)$ from $n=1$ to $2$. Use the intersection with all the stated tests, equivalently their successive finite maxima since the maximum-weight power sum is bounded by the sum of the corresponding power sums. Thus 22F gives a Fréchet space.

For fixed $n$ and a bounded set with power sums bounded by $M_k$ at weight $k$, the tail $i>R>n+1$ contributes at most $M_{n+1}/R$ to the $n$th sum by the weight ratio. On the remaining rows take $k>R$. For $j>J$ the ratio $\omega_n/\omega_k$ is bounded by $R^n J^{n-k}$, hence this contribution is at most $M_k R^n J^{n-k}$. Choose $R$ then $J$ for arbitrarily small tails. Finite rectangles have bounded projections and hence finite nets. Combining finitely many tests proves total boundedness. Closed bounded sets are compact by completeness, and Baire gives barrelledness.

(b) For $p>1$ choose integer $n>p-1$. Hölder down each column bounds the absolute column sum by
```math
\left(\sum_i\vert x(i,j)\vert^p\omega_n(i,j)\right)^{1/p}
\left(n+\sum_{i>n}i^{-n/(p-1)}\right)^{1/q}.
```
Sum the $p$th powers over columns. For $p=1$ use weights at least one. This proves continuity and absolute convergence. To lift $y\in\ell^p$ choose increasing integer cutoffs $J_k$ with $J_1=1$ and $\sum_{j\ge J_k}\vert y_j\vert^p\le2^{-k^2}$ for $k\ge2$. For $J_k\le j<J_{k+1}$ put $y_j$ only in row $k$. For fixed $n$ the first $n$ blocks are finite and later blocks contribute at most $\sum_{k>n} k^n2^{-k^2}$, proving membership and surjectivity. The Fréchet open mapping theorem gives openness and the quotient by the closed kernel. Pairing gives the proposed constant-column transpose by absolute summability and Hölder. It is injective by surjectivity and its range is the weak-star closed kernel annihilator since openness makes every descended continuous functional continuous on the quotient.
