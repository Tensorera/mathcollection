# 16.9.4(1)

**Label:** 16.9.4(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s09-absolute-multipliers.tex#L128)

Suppose $\|P_Sh\|_p\leq K\|h\|_1$ on polynomials for some $p>0$. The absolute multipliers of $C_S$ are exactly the sequences with $\varphi|_S\in\ell^2(S)$. Sufficiency follows from Cauchy–Schwarz and Plancherel.

For necessity the closed graph theorem gives $\sum_{n\in S}|\varphi(n)\widehat f(n)|\leq C\|f\|_\infty$ on $C_S$. For finite $F\subset S$ and independent signs $\rho_n$, extend the functional $\check f\mapsto\sum_{n\in F}\rho_n\varphi(n)\widehat f(n)$ by Hahn–Banach to a measure $\mu$ of norm at most $C$. Character testing gives the indicated signed coefficients on $F$ and zero on $S\setminus F$. Choose a polynomial $P$ with $\widehat P=1$ on $F$ and $\|P\|_1\leq2$ by the Fejér-kernel construction. Then $g=\sum_{n\in F}\rho_n\varphi(n)e_n=P_S(P*\mu)$ satisfies $\|g\|_p\leq2KC$.

Average the $p$th power and apply the lower Khintchine inequality at each $x$. Tonelli gives $c_p^p(\sum_{n\in F}|\varphi(n)|^2)^{p/2}\leq(2KC)^p$. The bound is independent of $F$, proving square summability. This argument works for all positive $p$, including quasi-norm exponents.
