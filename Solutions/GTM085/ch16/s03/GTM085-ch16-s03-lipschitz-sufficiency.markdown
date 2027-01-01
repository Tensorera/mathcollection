# 16.3.9 (sufficiency and multiplier symbols)

**Label:** 16.3.9 (sufficiency and multiplier symbols)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L334)

Suppose $k\in L^1$ and $M=\sup_a\|T_ak-k\|_1/\omega(a)<\infty$ over the increments used in the norm. For $f\in C$, $g=k*f$ is continuous by uniform continuity of $f$. Young's inequality gives $\|g\|_\infty\leq\|k\|_1\|f\|_\infty$ and

$$\|T_ag-g\|_\infty\leq\|T_ak-k\|_1\|f\|_\infty\leq M\omega(a)\|f\|_\infty.$$

Thus convolution is continuous into $\Lambda_\omega$, with norm at most $\|k\|_1+M$. It is linear and commutes with translations and polynomial convolutions. Its symbol is $\widehat k$. Conversely, every multiplier with this range defines an m-operator by the closed graph theorem and coefficient identities, so the necessity argument gives such a kernel. This characterizes the symbols. As in (16.3.19), the supremum must be local unless additional hypotheses control $\omega$ away from zero.
