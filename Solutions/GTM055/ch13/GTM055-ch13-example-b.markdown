# Chapter 13 · Example B.

**Label:** Example B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L408-L448)

**Status:** Solved

The estimate $\|Ly\|_\infty\leq\|y'\|_\infty+\|p\|_\infty\|y\|_\infty$ and $|y(c)|\leq\|y\|_\infty$ make $y\mapsto(Ly,y(c))$ bounded in the $C^1$ norm. With $P(t)=\int_c^t p(s)\,ds$, the unique solution for data $(q,\alpha)$ is

$$y(t)=e^{P(t)}\left(\alpha+\int_c^t e^{-P(s)}q(s)\,ds\right),$$

as follows by differentiating $e^{-P}y$. Thus the data map is a bounded bijection between Banach spaces and has bounded inverse. More explicitly, with $A=e^{(b-a)\|p\|_\infty}$, differences of two solutions satisfy $\|\Delta y\|_\infty\leq A(|\Delta\alpha|+(b-a)\|\Delta q\|_\infty)$ by bounding $e^{P(t)-P(s)}$ along the integration interval. Also $\|\Delta y'\|_\infty\leq\|p\|_\infty\|\Delta y\|_\infty+\|\Delta q\|_\infty$. These estimates give joint continuous dependence, and for fixed $q$ one can take $M=A$ in the initial-value assertion.

For order $k$, use the bounded data map from $C^k$ with the sum of the uniform derivative norms to $C\oplus_1\mathbb C^k$ taking $y$ to its equation residual and its first $k$ initial data of orders zero through $k-1$. The existence and uniqueness theorem for the corresponding first-order linear system gives bijectivity, so bounded inversion again gives continuous dependence.
