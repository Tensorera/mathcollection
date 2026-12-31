# GTM064 · Chapter 2 · 2.2.4. (completeness)

- **Label:** 2.2.4. (completeness)
- **Statement:** [§2.2.4, line 326](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch02-s02-translates-of-functions-characters-and-exponentials-the-invariant-integral.tex#L326)
- **Status:** Solved

For finite $k$, a Cauchy sequence $f_j$ in (2.2.16) gives uniformly Cauchy sequences $D^hf_j$ for $0\le h\le k$. Their uniform limits $u_h$ are continuous and periodic. Passing to the limit in the fundamental theorem of calculus gives $u_h(x)-u_h(0)=\int_0^xu_{h+1}(t)\,dt$ for $h<k$. Hence $u_h=D^hu_0$, and convergence in the finite maximum norm follows. This includes $k=0$.

For (2.2.17), $t/(1+t)$ is increasing, subadditive and vanishes only at zero, so the weighted sum defines a metric. It is bounded by $2$, ruling out a norm on this nonzero space. A Cauchy sequence in this metric is Cauchy in each finite norm because every fixed nonnegative summand tends to zero on differences. The finite-norm limits all have the same uniform limit $u_0$, hence $u_0$ is smooth. To obtain convergence in the metric, first bound the tail after $K$ by $\sum_{k>K}2^{-k}$ and then use finite-norm convergence on the first $K+1$ terms.
