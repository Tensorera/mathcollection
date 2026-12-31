# Chapter 11 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L40-L46)

**Status:** Solved

Linearity follows by differentiating finite linear combinations. The polynomials belong to every $C^{(k)}$ and are uniformly dense in $C([a,b])$ by the Weierstrass approximation theorem applied to real and imaginary parts. Hence each stated linear manifold is dense.

The sum of the derivative suprema is absolutely homogeneous and subadditive, and its zeroth term ensures definiteness. If $f_n$ is Cauchy in this norm, then for $0\le j\le k$ the continuous functions $f_n^{(j)}$ converge uniformly to continuous limits $g_j$ by completeness of $C([a,b])$. For $j<k$ the fundamental theorem of calculus gives $f_n^{(j)}(t)-f_n^{(j)}(a)=\int_a^t f_n^{(j+1)}(u)\,du$. Uniform convergence allows passage to the limit, giving $g_j(t)-g_j(a)=\int_a^t g_{j+1}(u)\,du$. Thus $g_j'=g_{j+1}$ with the indicated one-sided endpoint derivatives. Induction gives $g_0\in C^{(k)}$ with derivatives $g_j$. Summing the finitely many uniform errors gives convergence of $f_n$ to $g_0$ in the stated norm, proving completeness.
