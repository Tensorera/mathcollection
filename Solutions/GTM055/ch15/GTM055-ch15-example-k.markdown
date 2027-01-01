# Chapter 15 · Example K.

**Label:** Example K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L591)

**Status:** Solved

Write $D=E^*$ for the prescribed dual and let $\mathcal T$ be the supremum of all locally convex topologies with dual $D$. Proposition 15.12 gives local convexity. Each $f\in D$ remains continuous under this refinement. The additional point requiring proof is that the refinement introduces no further continuous linear functionals.

Suppose $g$ is $\mathcal T$-continuous. A basic zero-neighborhood contained in $\{|g|<1\}$ involves only finitely many of the constituent topologies $\mathcal T_1,\ldots,\mathcal T_n$. Choose continuous pseudonorms $p_i$ for these respective topologies, rescaling finite maxima as needed, so that $\max_i p_i(x)<1$ implies $|g(x)|<1$. Scaling yields $|g(x)|\leq\max_i p_i(x)$, including the common kernel by applying the implication to arbitrary multiples.

On the diagonal subspace of $E^n$ define $G(x,\ldots,x)=g(x)$. It is dominated by the pseudonorm $P(x_1,\ldots,x_n)=\max_i p_i(x_i)$. Proposition 14.4 gives a linear extension with the same bound. Its coordinate restrictions $g_i$ satisfy $|g_i(x)|\leq p_i(x)$, so $g_i\in D$. Evaluating on the diagonal gives $g=\sum_i g_i\in D$. Thus the supremum has precisely the prescribed dual and is the finest such topology. The topology induced by $D$ is the coarsest one, since finite linear combinations of its defining functionals exhaust its continuous dual by the finite-kernel argument of Problem J.
