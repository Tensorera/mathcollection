# Chapter 14 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L88-L118)

**Status:** Solved

Let $S$ be the left shift and $\mathcal P$ the finite equal-weight averages of its nonnegative powers. Read the infimum in the first display as ranging over these averages and the supremum over coordinates. Write $p_0(x)=\inf_{A\in\mathcal P}\sup_n(Ax)_n$. Replacing a supremum by a limit superior can only decrease this infimum. Conversely $S^kA\in\mathcal P$ and $p_0(x)\leq\sup_{n\geq k}(Ax)_n$ for every $k$. Letting $k\to\infty$ and taking the infimum over $A$ gives the opposite inequality.

Positive homogeneity is immediate. The averages commute, preserve order and constants, and are closed under composition. Thus $p_0(x+y)\leq\sup_n(AB(x+y))_n\leq\sup_n(Ax)_n+\sup_n(By)_n$. Taking independent infima proves subadditivity. Proposition 14.6 applied to the zero functional on the zero subspace gives a real-linear $\varphi_0\leq p_0$.

Averaging $x-Sx$ over the first $N$ shifts produces $(x-S^Nx)/N$. Both signs have sup norm at most $2\|x\|_\infty/N$, so domination applied to both signs gives $\varphi_0(x-Sx)=0$. Iteration proves (13). For $x\geq0$, $p_0(-x)\leq0$ gives $\varphi_0(x)\geq0$. Taking the identity average in the limit-superior formula gives $\varphi_0(x)\leq p_0(x)\leq\limsup x$. Applying this to $-x$ gives $\varphi_0(x)\geq\liminf x$. For a convergent sequence these bounds coincide with its limit.
