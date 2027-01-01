# 12.13.3 (measures on Z)

**Label:** 12.13.3 (measures on Z)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s13-the-dual-form-of-bochner-s-theorem.tex#L37-L47)

Let $\delta_n$ denote the sequence supported at $n$ with value one there and define $\lambda(n)=\Lambda(\delta_n)$. For a finite set $E$, take $v(n)=\overline{\lambda(n)}/|\lambda(n)|$ where $n\in E$ and $\lambda(n)\ne0$, and zero otherwise. Then $\|v\|_\infty\leq1$ and $\sum_{n\in E}|\lambda(n)|=\Lambda(v)\leq\|\Lambda\|$. Taking the supremum over finite sets gives $\lambda\in\ell^1$.

Linearity gives the desired formula for finitely supported sequences. Truncations converge uniformly for each $\phi\in c_0$, so continuity yields $\Lambda(\phi)=\sum_n\lambda(n)\phi(n)$. Conversely any $\ell^1$ sequence defines this bounded functional of norm at most $\|\lambda\|_1$, and the preceding finite-set test proves equality. Testing on $\delta_n$ proves uniqueness and shows that a positive functional has nonnegative coefficients. Nonnegative coefficients plainly give positivity by the series formula.
