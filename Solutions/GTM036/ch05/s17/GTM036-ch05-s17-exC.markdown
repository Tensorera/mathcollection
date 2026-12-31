# GTM036 · 17C

- **Statement:** [ch05-ex02-problems.tex · 17C](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex02-problems.tex)
- **Status:** Solved

(a) Norm convergence implies both conditions by continuity. Conversely the zero limit is immediate from the norms. Otherwise normalize the eventual nonzero vectors and the limit. Weak convergence persists since the divisors converge to a nonzero value. A norm-one Hahn–Banach functional taking value one at the normalized limit tends to one on the midpoints, forcing midpoint norms to one. Uniform convexity gives norm convergence, and rescaling finishes.

(b) Use the square root of the sum of squared norms, equivalent to the maximum. For pairs of unit vectors with midpoint norms tending to one, the two vectors of component lengths have Euclidean norms one and their midpoint norms tend to one by triangle inequality. Their difference tends to zero by the parallelogram law. Pass along any subsequence to a further subsequence where both length pairs converge to a common pair. Component midpoint lengths tend to the respective limits since bounded by the averaged lengths and their squared sum tends to one. Zero limiting components give vanishing differences. In each positive component normalizing both entries gives midpoint norm tending to one by the triangle inequality and convergence of lengths, hence vanishing differences by uniform convexity. Therefore full differences tend to zero, proving uniform convexity by contradiction with any fixed failing tolerance.

(c) The Euclidean plane is uniformly convex by the parallelogram law whereas the maximum ball has flat sides. In an infinite dimensional Hilbert space choose a unit vector in the common kernel of each finite family of tests, directed by inclusion. This net tends weakly to zero. Append constant coordinate one. The maximum norm stays one, equal to the limit norm, but distances stay one. For the equivalent square-sum norm (a,b) apply.

(d) In $\ell^1$ weak convergence gives coordinate convergence. Choose a finite head carrying all but $\epsilon$ of the limit norm. Its absolute sums converge, so convergence of total norms bounds eventual tails by $2\epsilon$. Add the head difference and both tails. Uniform convexity fails since two coordinate unit vectors have midpoint norm one.
