# GTM036 · 20L

- **Statement:** [ch05-ex05-problems.tex · 20L](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex05-problems.tex)
- **Status:** Solved

(a) Completeness is missing. Finite sequences with Euclidean norm are uniformly convex by the parallelogram identity but not reflexive by 20C in $\ell^2$. For the Banach version uniform convexity extends to pairs in the closed unit ball. Otherwise sequences separated by a fixed tolerance with midpoint norms tending to one have both norms tending to one, and normalization contradicts uniform convexity.

For a bidual unit vector $z$, choose a unit dual test with real value at $z$ above $1-\delta$ by rotation and the norm definition. The corresponding strict real slice of the original ball has diameter at most $\epsilon$ by the ball version with $\delta$ chosen for $\epsilon$. The canonical ball is weak-star dense in the bidual ball by bipolarity, so $z$ lies in the weak-star closure of this slice. Distances there remain at most $\epsilon$ by weak-star lower semicontinuity of the norm on differences. Thus $z$ is approximated in norm by original vectors. Completeness closes the canonical image, proving surjectivity.

(b) Take the square-summable direct sum of the finite dimensional $\ell^1$ spaces of dimensions $2^n$. It is reflexive since its dual is the square-summable sum of the component duals (Cauchy–Schwarz gives one bound, finite tuples of norming vectors weighted by the component dual norms give the reverse, and finite truncations are dense). Repeat for the bidual and use finite dimensional reflexivity.

If an equivalent uniformly convex norm lay between $c$ and $C$ times the original, start in one block with the coordinate vectors and repeatedly average adjacent pairs. Each resulting vector is a probability vector of original norm one, and siblings have disjoint supports, hence distance at least $2c$ in the new norm. If a level has norm bound $R\le C$, dividing by $R$ and using ball uniform convexity at $2c/C$ bounds the next level by $R(1-\delta)$ with fixed $\delta>0$. For arbitrarily deep blocks this drops below $c$, impossible.
