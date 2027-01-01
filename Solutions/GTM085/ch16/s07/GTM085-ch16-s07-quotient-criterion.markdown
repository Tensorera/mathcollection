# 16.7.5(1) (criterion for quotient multipliers)

**Label:** 16.7.5(1) (criterion for quotient multipliers)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L54)

For Banach spaces $F,G$ satisfying the standing hypotheses, define $R_Sg=(\widehat g(n))_{n\in S}$ and give $R_SG$ the quotient norm $\|b\|_{R_SG}=\inf\{\|g\|_G:R_Sg=b\}$, interpreted as infinity when there is no representative. The kernel $I=\ker R_S$ is closed by continuity of coefficient evaluation, so this range with its quotient norm is a Banach space.

An exact boundedness criterion is

$$\sup_{\|f\|_F\leq1}\inf_{R_Sg=\phi R_Sf}\|g\|_G<\infty.$$

Sufficiency is immediate. Conversely, existence of representatives for all $f$ defines a linear map $f\mapsto\phi R_Sf$ into $R_SG$. Its graph is closed because convergence in both spaces implies convergence of all relevant coordinates. The closed graph theorem gives the displayed estimate. When polynomials are dense in $F$, it suffices to test this estimate on polynomials and extend by completeness and coefficient convergence. This gives a quotient-norm formulation for general Banach pairs, without asserting a general extension theorem.
