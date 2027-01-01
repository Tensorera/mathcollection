# Chapter 12 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L164-L176)

**Status:** Solved

Submultiplicativity gives $0\leq\|x^n\|^{1/n}\leq\|x\|$, hence the asserted bounds on $s$. For $\lambda\ne0$ the upper limit of the $n$th roots of the norms of the terms is $s/|\lambda|$. If this is less than one, the norms are eventually bounded by a summable geometric sequence, so completeness gives convergence. If it exceeds one, the terms fail to tend to zero. At $\lambda=0$ the displayed series is undefined.

For $|\lambda|>s$, multiplying the partial sum $\sum_{n=0}^N x^n/\lambda^{n+1}$ on either side by $\lambda1-x$ gives $1-x^{N+1}/\lambda^{N+1}$. Passing to the limit gives the stated inverse and spectral inclusion. The spectrum is closed because the invertible group is open, hence compact by the inclusion. Apply this to the Banach algebra of bounded operators to obtain the operator assertion. The new bound can be strictly smaller than the norm, as a nonzero square-zero operator illustrates.
