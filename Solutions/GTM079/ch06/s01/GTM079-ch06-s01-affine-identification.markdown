# §6.1 — The affine identification of M(X) with positive functionals

**Label:** §6.1 — The affine identification of M(X) with positive functionals

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L68)

For $\mu\in M(X)$ define $J_\mu(f)=\int f\,d\mu$. This is complex linear, positive and normalized. The estimate $|J_\mu(f)|\le\|f\|_\infty$ gives norm at most one, and evaluation on the constant one gives norm exactly one. Theorem 6.2 yields injectivity, and Theorem 6.3 yields surjectivity onto normalized positive continuous linear functionals.

Even if continuity is not assumed separately, positivity and normalization imply it. Real continuous functions are differences of nonnegative ones, so their values under $J$ are real. For any complex $f$ choose a unit scalar $u$ such that $uJ(f)=|J(f)|$. Then $|J(f)|=J(\operatorname{Re}(uf))\le\|f\|_\infty J(1)=\|f\|_\infty$ by positivity.

Finally integration against a convex combination gives $J_{p\mu+(1-p)m}(f)=pJ_\mu(f)+(1-p)J_m(f)$ for every $f$ and every $p\in[0,1]$. Thus the identification is affine and its image is a convex subset of the dual unit ball. The second measure in the source formula is $m$ throughout.
