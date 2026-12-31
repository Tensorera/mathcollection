# Chapter 14 · Example B.

**Label:** Example B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L185-L231)

**Status:** Solved

For $f\in(\ell_1)^*$ let $\alpha_n=f(e_n)$. Testing unit vectors shows that $a=(\alpha_n)$ belongs to $\ell_\infty$ and $\|a\|_\infty\leq\|f\|$. The restriction to $L_m$ is $\sum_{n=0}^m\alpha_n\xi_n$ by linearity. The truncations $x^{(m)}$ converge in $\ell_1$ to $x$, so continuity yields $f(x)=\lim_m f(x^{(m)})=\sum_{n\geq0}\alpha_n\xi_n$.

Conversely every bounded $a$ gives an absolutely convergent series with $|f_a(x)|\leq\|a\|_\infty\|x\|_1$. Testing $e_n$ gives the reverse norm inequality after taking the supremum over $n$. Coefficients are uniquely recovered from these same vectors, and the formula is linear in $a$. This proves the claimed surjective isometry.
