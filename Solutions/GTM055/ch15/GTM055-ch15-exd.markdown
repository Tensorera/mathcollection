# Chapter 15 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L28-L42)

**Status:** Solved

Let $\|x_n\|_1=1$. If any coordinate fails to tend to zero, its evaluation is already a suitable functional. Otherwise all coordinates tend to zero. Start with $m_0=-1$ and $k_0=0$. Given the preceding indices, choose $k_j>k_{j-1}$ with $\sum_{m\leq m_{j-1}}|x_{k_j}(m)|<1/6$, using coordinate convergence on a finite set. Choose $m_j>m_{j-1}$ with $\sum_{m>m_j}|x_{k_j}(m)|<1/6$ using summability. The disjoint blocks $D_j=\{m_{j-1}+1,\ldots,m_j\}$ thus carry mass greater than $2/3$ of $x_{k_j}$.

On $D_j$ choose unit scalars $\omega_m$ so $\omega_mx_{k_j}(m)=|x_{k_j}(m)|$. Set remaining coefficients to zero. The bounded sequence defines $f\in(\ell_1)^*$, and the reverse triangle inequality gives $|f(x_{k_j})|>2/3-1/3=1/3$. Its values cannot tend to zero.

If $x_n$ converges weakly to $x$ but fails to converge in norm, choose a subsequence with $\|x_{k_j}-x\|_1\geq\varepsilon>0$. The normalized differences are unit vectors, yet for every $f$ their evaluations tend to zero because the numerators tend to zero and the denominators are bounded below. This contradicts the first part. The converse follows immediately from boundedness of each dual functional.
