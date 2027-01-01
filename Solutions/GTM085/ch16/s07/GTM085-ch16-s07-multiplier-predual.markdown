# 16.7.3 (a space of continuous functions dual to the multiplier algebra)

**Label:** 16.7.3 (a space of continuous functions dual to the multiplier algebra)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L42)

For $1<p<\infty$ let $X$ consist of sums $u=\sum_j f_j*g_j$ with $f_j\in L^p$, $g_j\in L^{p'}$ and $\sum_j\|f_j\|_p\|g_j\|_{p'}<\infty$. Give $X$ the infimum of these sums as norm. Hölder gives uniform convergence to a continuous function and $\|u\|_\infty\leq\|u\|_X$. Completeness follows by choosing representations of the terms of an absolutely summable series in $X$ with summable errors and concatenating them.

A multiplier $U$ induces $L_U(u)=\sum_j(Uf_j*g_j)(0)$. This is independent of the representation. Indeed, replacing $U$ by $F_N*U$ makes the expression depend only on the finitely many coefficients of $u$, and the expressions converge to the stated sum by strong convergence and the summable bound $\|U\|\|f_j\|_p\|g_j\|_{p'}$. Hence $\|L_U\|\leq\|U\|$.

Conversely, for $L\in X^*$ define $Uf$ by $(Uf*g)(0)=L(f*g)$ for $g\in L^{p'}$. Duality yields $Uf\in L^p$ and $\|U\|\leq\|L\|$. The identity $(T_af)*g=f*(T_ag)$ gives translation commutation, hence the multiplier property. These constructions are inverse by the defining pairings, proving the isometric duality.
