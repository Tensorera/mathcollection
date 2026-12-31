# Chapter 9 · O.

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L276-L286)

**Status:** Solved

(i) The supremum formula immediately supplies a positive-$\nu$ subset of finite $\mu$ measure whenever $\nu(E)>0$. Conversely assume this subset property and let $s$ be the supremum of $\nu(F)$ over $F\subset E$ with $\mu(F)<\infty$. If $s=\infty$, monotonicity gives equality. Otherwise choose such $F_n$ with values tending to $s$, and let $G_n=\bigcup_{j\le n}F_j$. These still have finite $\mu$ measure, and $\nu(G_n)\to s$. Their union $G$ has $\nu(G)=s$. If $\nu(E\setminus G)>0$, take a subset $H$ there with $\mu(H)<\infty$ and $\nu(H)>0$. Then $\nu(G_n\cup H)=\nu(G_n)+\nu(H)>s$ for some $n$, contradicting the supremum. Thus $\nu(E)=s$.

(ii) The sets of finite counting measure are exactly the finite sets. Accessibility therefore means precisely $\nu(E)=\sum_{x\in E}w_x$ for every $E\subset X$, with $w_x=\nu(\{x\})\in[0,\infty]$ and the indexed sum defined by finite subsums. Conversely any such weights define a measure because disjoint countable grouping of nonnegative sums preserves their total, and the finite-subsum definition gives accessibility. For a finite measure only countably many weights can be positive, since each level $w_x\ge1/n$ is finite.
