# 15.4.1 (properness and meagreness)

**Label:** 15.4.1 (properness and meagreness)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s04-counterexamples-concerning-the-parseval-formula-and-hausdorff-young-inequalities.tex#L4)

For $p=1$ the range lies in $c_0$ by Riemann–Lebesgue, so the constant sequence one is excluded from the range in $\ell^\infty$. For $1<p<2$ enumerate an infinite Sidon set as $E=\{n_j\}$ and put $a(n_j)=j^{-1/2}$, with zero values elsewhere. Since $p'>2$, this belongs to $\ell^{p'}$ but its restriction to $E$ does not belong to $\ell^2$. The restriction theorem 15.3.3 excludes it from $\mathcal FL^p$.

For meagreness let $U:L^p\to\ell^{p'}$ denote Fourier transformation and $K_m$ the closure of the image of the radius-$m$ ball. Each $K_m$ is convex and balanced. If one had nonempty interior, by symmetry and convexity it would contain a ball of some radius $r>0$ about zero. For arbitrary target $y$ choose a preimage approximation of norm at most $2m\|y\|/r$ reducing the residual to at most half its norm, by scaling that inclusion. Repeating on residuals gives a summable sequence of inputs whose sum maps to $y$ by continuity. This would make $U$ onto, contrary to properness. Thus every $K_m$ is nowhere dense. The range is contained in their countable union and is meagre.
