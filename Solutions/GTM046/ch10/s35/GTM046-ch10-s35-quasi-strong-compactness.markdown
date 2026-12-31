# Let us mention a few classical cases in which $P(x, S)$ is quasi-strongly compact and invite the reader to check it.

**Label:** Let us mention a few classical cases in which $P(x, S)$ is quasi-strongly compact and invite the reader to check it.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch10-s35-35-ergodic-theorems-on-banach-spaces.tex#L458-L488)

**Status:** Solved

Work on finite signed or complex measures with total variation norm. A positive substochastic kernel has norm bounded by its maximal row mass.

**1.** A finite transition matrix has finite rank, hence is compact.

**2.** A bounded density kernel $K$ maps measures boundedly to $L^2(\mu)$ densities since $|\int p(x,y)\,d\nu(x)|\le\|p\|_\infty\|\nu\|$. Acting next on $L^2(\mu)$ densities, it is Hilbert–Schmidt since $p\in L^2(\mu\otimes\mu)$. Approximation in that norm by finite sums of rectangular simple functions proves compactness. The inclusion of $L^2$ densities into measures is bounded since $\mu$ is a probability. Thus $K^2$ is compact.

**3–4.** Fixing one $y$ in case 3 gives case 4 with $\mu=P^h(y,\cdot)$. In case 4 one can choose a jointly measurable density bounded by $c$ on a standard Borel space, for instance by taking limits of the ratios on refining finite generating partitions under $\mu$, with zero on null cells and clipping to $[0,c]$. Martingale convergence gives the required density separately for each $x$. Case 2 now applies to $P^h$.

**5.** Write each row of $P^h$ as its absolutely continuous and singular parts relative to $\mu$. The density $p_0$ may be chosen jointly measurable by the same partition ratios, using the density convergence argument for singular measures. The symbols $v_0$ and $p_0$ on lines 471–476 refer to the same density. Cut it down to $p=\min(p_0,1/\epsilon)$ and call the resulting kernel $K$. The positive remainder $Q$ is supported rowwise on the union of a singular null support and $\{p_0>1/\epsilon\}$, of $\mu$-measure at most $\epsilon$. The hypothesis gives $\|Q\|\le1-\epsilon$.

Every word containing two occurrences of $K$ contains a segment $KQ^jK$. The kernel $Q^jK$ still has a bounded density relative to $\mu$ by integration, so the factorization in case 2 makes this segment compact. In $(K+Q)^k$, the sum of the remaining words has norm at most $(k+1)(1-\epsilon)^{k-1}$, eventually less than one. Thus a power differs from a compact operator by norm less than one, as required.
