# §4.11 — The supremum of sequence entropies

**Label:** §4.11 — The supremum of sequence entropies

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-sequence-entropy.tex#L22)

Let $K$ be the full discrete-spectrum factor. For every finite $\alpha$ one has $\sup_\Gamma h_\Gamma(T,\alpha)=H(\alpha\mid K)$. For the upper bound adjoin a finite $K$ partition $\beta$ at all sampled times and use $h_\Gamma(T,\beta)=0$ and the conditional chain bound $nH(\alpha\mid\beta)$. Approximate $K$ in conditional entropy. For the lower bound apply the mean-square correlation argument of Theorem 4.38 simultaneously to $1_A-E(1_A\mid K)$ for all atoms $A$ and the indicators of the previous join. Jensen's inequality gives conditional entropy at each new time at least $H(\alpha\mid K)-\epsilon$.

On standard probability spaces disintegrate over $K$. The mass assigned by the conditional measure to the sampled point is invariant under $T$, by equivariance of disintegration, hence constant almost everywhere. If it is positive it equals $1/k$ and almost every conditional measure is uniform on $k$ points. Otherwise the conditional measures are nonatomic. Along increasing finite generating partitions, the information of the containing atom increases to minus the logarithm of that point mass. Monotone convergence gives respectively $\log k$ or infinity for the supremum.

The converse formulation in line 22 fails for an arbitrary discrete-spectrum factor. Irrational rotation by $a$ on the circle factors by $x\mapsto kx$ onto rotation by $ka$ with exactly $k>1$ preimages everywhere, but its sequence entropies all vanish. The fiber description works for the maximal discrete-spectrum factor with essential fibers. The section's arbitrary probability space also lacks the stated standard-space disintegration hypotheses.
