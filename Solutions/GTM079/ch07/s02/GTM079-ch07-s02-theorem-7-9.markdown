# Theorem 7.9

**Label:** Theorem 7.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L239-L257)

Use the ball covers $\alpha_\varepsilon$ and $\gamma_\varepsilon$ of Corollary 7.7.1. Its cardinality inequalities give, after normalized logarithms and lower limits,

$h^*(T,\alpha_\varepsilon)\le\liminf_n n^{-1}\log r_n(\varepsilon,X)\le\liminf_n n^{-1}\log s_n(\varepsilon,X)\le h^*(T,\gamma_\varepsilon)$.

The outer quantities are actual limits in the time variable by Theorem 7.1. The diameters of these covers are at most $4\varepsilon$ and $\varepsilon$ respectively. Choose $\varepsilon=1/k$ and let $k\to\infty$. Theorem 7.6 makes both outer quantities converge to $h^*(T)$, which equals $h(T)$ by Theorem 7.8. Squeezing gives that value for both middle expressions, including when it is infinite.

Finally each middle expression is nondecreasing as $\varepsilon$ decreases by the finite-time monotonicity inequalities. Thus the limits along $1/k$ equal the full limits as $\varepsilon\downarrow0$. This proves both lower-limit formulas. It does not assert convergence in time at every fixed resolution.
