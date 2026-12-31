# Chapter 11 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L192)

**Status:** Solved

The coordinate inequality $\|a x_\gamma+b y_\gamma\|\le |a|\|x_\gamma\|+|b|\|y_\gamma\|$ shows that bounded families form a linear manifold. Taking suprema gives subadditivity, scalar homogeneity follows by factoring out the scalar modulus, and vanishing of the supremum forces each coordinate to vanish.

Assume all factors complete. For a sup-norm Cauchy sequence $x^{(n)}$, every coordinate is Cauchy and converges to some $x_\gamma$. Given $\varepsilon>0$, choose $N$ so that $\|x^{(n)}-x^{(m)}\|_\infty<\varepsilon/2$ for $m,n\ge N$. Let $m\to\infty$ in each coordinate to obtain $\|x^{(n)}_\gamma-x_\gamma\|\le\varepsilon/2$ for all $\gamma$ and $n\ge N$. Taking $n=N$ proves boundedness of the limit family, and taking the supremum proves convergence in norm.

Conversely insert a Cauchy sequence from a fixed factor in its coordinate and put zeros elsewhere. This is an isometric embedding. A limit in the complete bounded-family space has zeros in all other coordinates and its given coordinate is the required limit in that factor. Thus every factor is complete.
