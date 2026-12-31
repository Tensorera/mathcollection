# Proposition 4.1

**Label:** Proposition 4.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s04-complex-line-bundles.tex#L8)

For the finite-dimensional paracompact smooth $n$-manifold $X$, use the covering-dimension theorem in its locally finite refinement form to obtain a locally finite trivializing refinement of multiplicity at most $n+1$. Alternatively first choose a refinement of bounded multiplicity and take a locally finite smooth partition of unity subordinate to it, grouped by the original refinement indices. At most $n+1$ grouped functions are positive at a point.

Let $\varphi_\alpha$ be these functions. For a nonempty index set $a$ of size $i+1$ define $W_{ia}$ by requiring $\min_{\alpha\in a}\varphi_\alpha>0$ and that this minimum exceed every function indexed outside $a$. Local finiteness makes this an open condition. Distinct sets of equal size cannot both consist of the strictly largest entries, so their $W_{ia}$ are disjoint. Each $W_{ia}$ lies inside a trivializing set for any index of $a$. Thus $W_i=\bigcup_{|a|=i+1}W_{ia}$ is trivializable by using separate frames on its disjoint open pieces.

At a point take $a$ to be all indices with positive value. Then $1\le |a|\le n+1$ and the point lies in $W_{|a|-1,a}$. Hence the $n+1$ open sets $W_0,\ldots,W_n$ suffice. The inference at line 10 from bounded multiplicity alone to local finiteness is invalid. For example pairwise disjoint intervals accumulating at zero together with the whole real line have multiplicity at most two and fail local finiteness at zero. The refinement or partition argument supplies the needed stronger property.
