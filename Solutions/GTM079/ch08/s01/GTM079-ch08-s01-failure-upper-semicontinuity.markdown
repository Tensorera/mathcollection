# §8.1 — Failure of upper semicontinuity of the entropy map

**Label:** §8.1 — Failure of upper semicontinuity of the entropy map

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L73)

Take $Y=\{0\}\cup\{1/n:n\ge1\}$ and $X=Y^{\mathbb Z}$, as required by the bilateral shift homeomorphism and bilateral sequences described in the source. For $j\ge2$ let $\mu_j$ be the independent product probability with equal weights on $1/(j-1)$ and $1/j$. Starting at $j=2$ avoids the undefined $1/0$. Each measure is shift invariant. Relabeling the two symbols gives a measure-preserving conjugacy to the fair binary Bernoulli shift, so $h_{\mu_j}(T)=\log2$.

In the compatible product metric $d(x,y)=\sum_{k\in\mathbb Z}2^{-|k|}|x_k-y_k|$, every point in the support of $\mu_j$ has distance at most $3/(j-1)$ from the zero sequence $z$. By uniform continuity of any $f\in C(X)$ this implies $|\int f\,d\mu_j-f(z)|\to0$. Equivalently one can first verify convergence on continuous finite-coordinate functions, which are uniformly dense by Stone–Weierstrass. Thus $\mu_j\to\delta_z$ weak*.

The point $z$ is fixed and its point mass has entropy zero. Hence $\limsup_jh_{\mu_j}(T)=\log2>0=h_{\delta_z}(T)$, disproving upper semicontinuity. The product indices printed in line 73 must run over all integers for the specified homeomorphism.
