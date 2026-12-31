# GTM154 · Chapter 6 · H.

- **Statement:** [ch04-s05-ex02-problems.tex · H.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s05-ex02-problems.tex)
- **Status:** Solved

(i) Coordinate distances form a nonnegative vector. Its $p$-norm including infinity is monotone under coordinate domination, so coordinate triangle inequalities followed by A or C give the product triangle inequality. Symmetry and separation hold coordinatewise. The maximum distance is at most the finite $p$ distance and the latter at most $n^{1/p}$ times the maximum. A finite maximum tends to zero exactly when each coordinate does.

(ii) The increasing transform $h(t)=t/(1+t)$ is subadditive since splitting the numerator of $h(s+t)$ and decreasing the denominators gives $h(s)+h(t)$. Each transformed distance thus satisfies the triangle bound. Summing with positive weights preserves this, symmetry and separation, and the sum is bounded by the weight sum. Vanishing distance implies vanishing of each summand and hence coordinate convergence since $h(\epsilon)>0$ for $\epsilon>0$. Conversely cut off a weight tail below half the tolerance and use coordinate convergence on the finite head for the rest. This criterion is independent of weights and applies to complex coordinates with summable $2^{-n}$.

(iii) Integer convergence in either scalar or discrete distance is eventual equality. Coordinatewise eventual equality is equivalent to eventual agreement on each finite prefix by taking the largest of finitely many thresholds. Apply G.
