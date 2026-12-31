# IV. Geometric probabilities. — Points on a line.

**Label:** IV. Geometric probabilities. — Points on a line.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss02-geometric-probabilities.tex#L33)

**Status:** Solved

For $n\ge1$ the minimum has survival $(1-x/l)^n$ for $0\le x\le l$. Integrating gives $l/(n+1)$. The count in an interval of length $a$ has mass $\binom nk(a/l)^k(1-a/l)^{n-k}$ by independent sampling. For fixed $x,a,k$ and $n/l\to\lambda>0$ the survival tends to $e^{-\lambda x}$, its mean to $1/\lambda$, and the count mass to $e^{-\lambda a}(\lambda a)^k/k!$. For disjoint fixed intervals of lengths $a_i$, the joint generating function $(1+\sum_i a_i(z_i-1)/l)^n$ tends to $\prod_i e^{\lambda a_i(z_i-1)}$, yielding independent Poisson counts.

The ordered points have density $n!/l^n$ on their ordered simplex by permutation symmetry. Passing to the successive gaps including both endpoint gaps has unit triangular Jacobian in the first $n$ gaps, with total length fixed at $l$. Requiring any one gap to exceed $x$ subtracts $x$ from the available total, giving volume ratio $(1-x/l)^n$. Hence each internal gap has density $(n/l)(1-x/l)^{n-1}$ and mean $l/(n+1)$. In the limit the requested probability element is $\lambda e^{-\lambda x}\,dx$ on $x\ge0$, with mean $1/\lambda$.
