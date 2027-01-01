# 7.9

**Label:** 7.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L97)

## Solution

Write $q=p^c$, with $c=1$ for odd $p$ and $c=2$ at two. If $\beta=\sum_{j\ge0}b_jp^j$, then $s_n(\beta)/(qp^n)$ has real base-$p$ expansion $0.b_{n+c-1}b_{n+c-2}\cdots b_0$ followed by zeros.

**(a)** For fixed $k$, membership in the half-open interval $[a/p^k,(a+1)/p^k)$ prescribes the first $k$ displayed digits, equivalently a particular reversed block of $k$ consecutive digits of $\beta$. Reversal permutes all blocks. Omitting the finitely many initial indices with too few digits does not change limiting frequencies. Thus normality gives frequency $p^{-k}$ for each such interval and conversely. Every interval can be bounded inside and outside by unions of these grid intervals with length difference at most $2p^{-k}$. Letting $k$ grow proves equivalence with uniform distribution.

**(b)** Define joint normality by requiring every length-$k$ block of successive digit vectors in $\{0,\ldots,p-1\}^r$ to have limiting frequency $p^{-rk}$, for each $k$. The same reversal argument identifies these blocks with the half-open grid cubes of side $p^{-k}$ in $[0,1)^r$. Approximation of boxes by unions of grid cubes proves the stated multidimensional equivalence.

**(c)** A rational dependence yields integers $a_j$, not all zero, with $\sum_j a_j\gamma_j=0$. Reduction modulo $qp^n$ gives $\sum_j a_js_n(\gamma_j)/(qp^n)\in\mathbb Z$ for every $n$. The nonconstant torus character $x\mapsto\exp(2\pi i\sum_j a_jx_j)$ is consequently one along the entire sequence. Its integral over the torus is zero. Uniform distribution would make the empirical averages tend to that integral, a contradiction.
