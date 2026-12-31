# Chapter VI, §9 — Choosing a nonroot uniformly

**Label:** Chapter VI, §9, verification of the parameter-dependent choice of a nonroot

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex08-exercise.tex#L123)

**Status:** Solved

On the branch where $F_q(\tau)\ne0$, put $a_k=F_k(\tau)/F_q(\tau)$ for $k<q$. The root bound gives $|x|\le\max(1,\sum_{k<q}|a_k|)$ for any root when $q>0$. Since $|u|\le1+u^2$, the number $\eta=q+1+\sum_{k<q}a_k^2$ strictly exceeds this bound. For $q=0$ a nonzero constant has no roots and $\eta=1$ works.

The numerator in the source must contain squared coefficients. The correct choice is $P=F_q^2$ and $Q=(q+1)F_q^2+\sum_{k<q}F_k^2$, giving $Q/P=\eta$ with both numerator and denominator nonzero. For example, the printed unsquared sum gives zero numerator for $F=X-2$. Partition by actual degree, imposing zero conditions on higher coefficients and a nonzero condition on the current leading coefficient, and apply the formula on each branch. The all-zero branch is separate. This gives the desired finite rational cover over ordered fields.
