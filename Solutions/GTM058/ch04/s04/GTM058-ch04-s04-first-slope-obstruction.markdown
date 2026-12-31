# Chapter IV, §4, embedded verification of the first-slope obstruction in Theorem 14

**Label:** Chapter IV, §4, embedded verification of the first-slope obstruction in Theorem 14

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s04-newton-polygons-for-power-series.tex#L215) · [Lemma 7](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s04-newton-polygons-for-power-series.tex#L115)

**Status:** Solved

If $f(X)=1+\sum_{i\ge1}a_iX^i$ has first slope $\lambda_1$, the supporting line at the origin gives $v_p(a_i)\ge i\lambda_1$ for every $i$. For any $x$ with $v_p(x)>-\lambda_1$, put $\delta=v_p(x)+\lambda_1>0$. Then $v_p(a_ix^i)\ge i\delta$ for $i\ge1$. The tail converges and its norm is at most $p^{-\delta}<1$. Hence $|f(x)|_p=1$, excluding a zero at such a point.

In the induction of Theorem 14, $f=(1-cX)f_1$ and $f_1$ converges on $D(p^{\lambda_1})$. If its first slope $\lambda'_1$ were smaller than $\lambda_1$, its supporting line would have to meet a positive-index point, since otherwise its radius would be $p^{\lambda'_1}<p^{\lambda_1}$. Lemma 7 would give a zero of $f_1$ of valuation $-\lambda'_1>-\lambda_1$, also a zero of $f$. The preceding bound excludes it. Therefore $\lambda'_1\ge\lambda_1$.
