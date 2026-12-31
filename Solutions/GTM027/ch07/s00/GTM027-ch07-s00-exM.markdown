# GTM027 · Chapter 7 · M

- **Statement:** [ch07-ex01-problems.tex, M](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch07-ex01-problems.tex)
- **Status:** Solved

(a) Convergence of a net of pairs is exactly convergence of each coordinate. The condition therefore says evaluation preserves all convergent nets and their specified limits, equivalent to continuity.

(b) Given $x_n\to x$ and open $W$ at $f(x)$, continuity puts the images under $f$ of $x$ and a tail inside $W$. This tail with its limit forms a compact set $K$ since an open at the limit covers all but finitely many terms. Compact-open convergence eventually gives $f_n[K]\subseteq W$, proving the assertion.

(c) The product of the two first-countable spaces is first countable, so sequential continuity from (b) implies evaluation continuity by choosing witnesses in a decreasing local base if it fails. For compact $K$ with $f[K]\subseteq W$ open, cover $\{f\}\times K$ by evaluation rectangles mapping into $W$. Finitely many suffice and intersecting their first sides gives a neighborhood controlling all $K$. To see directly that continuous sequential convergence forces compact-open convergence, failure on this test gives increasing indices $n_j$ and $x_j\in K$ with $f_{n_j}(x_j)\notin W$. Compact first-countable $K$ is sequentially compact by 5.E. Extract a subsequence converging to $x\in K$ and fill unused indices with $x$. This contradicts continuous convergence since $f(x)\in W$.
