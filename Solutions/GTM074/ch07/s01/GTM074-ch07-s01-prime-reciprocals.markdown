# 7 THE DISTRIBUTION OF THE PRIMES

**Label:** §7 — Reciprocal primes in a reduced progression

**Status:** Solved

[Source, lines 158–191](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch07-the-distribution-of-the-primes.tex#L158-L191)

Fix $q$ and $(a,q)=1$. For a nonprincipal character the source establishes $\sum_{n\le x}\chi(n)\Lambda(n)/n=O_q(1)$. Removing powers of exponent at least two costs at most $\sum_p\log p/[p(p-1)]<\infty$. Thus $B(t)=\sum_{p\le t}\chi(p)\log p/p$ is bounded. Partial summation gives

$$\sum_{x<p\le y}\frac{\chi(p)}p=\frac{B(y)}{\log y}-\frac{B(x)}{\log x}+\int_x^y\frac{B(t)}{t\log^2t}\,dt.$$

The limit as $y\to\infty$ exists with tail $O_q(1/\log x)$. For the principal character, (5) gives $\log\log x+C-\sum_{p\mid q}1/p+O(1/\log x)$ for $x\ge q$. Multiply each character sum by $\bar\chi(a)/\phi(q)$ and add. Orthogonality selects the primes in the required progression and yields $\log\log x/\phi(q)+A(q,a)+O_q(1/\log x)$, where $A$ combines the limiting constants.

Convergence alone in (6) would give only $o(1)$. The bounded weighted sums in its proof supply the stated rate.
