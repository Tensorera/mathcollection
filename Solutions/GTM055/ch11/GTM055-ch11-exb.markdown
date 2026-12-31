# Chapter 11 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L10-L16)

**Status:** Solved

Let $p,q>1$ satisfy $1/p+1/q=1$. If $a,b$ are nonzero, apply A termwise to $u_i=|a_i|/\|a\|_p$ and $v_i=|b_i|/\|b\|_q$. Summing over the sequence gives $\sum_i u_iv_i\le1/p+1/q=1$ by monotone passage through finite sums. Thus $\sum_i|a_ib_i|\le\|a\|_p\|b\|_q$. The zero cases are immediate.

For $a,b\in\ell_p$, let $c_i=|a_i+b_i|$ and $C_N=(\sum_{i=0}^N c_i^p)^{1/p}$. Apply Hölder to $a$ and then $b$ against the sequence equal to $c_i^{p-1}$ through index $N$ and zero thereafter. Its $q$-norm is $C_N^{p-1}$. Hence $C_N^p\le\sum_{i=0}^N(|a_i|+|b_i|)c_i^{p-1}\le(\|a\|_p+\|b\|_p)C_N^{p-1}$. Dividing when positive gives $C_N\le\|a\|_p+\|b\|_p$, also true for zero. Passage to the limit proves Minkowski and membership of $a+b$ in $\ell_p$. At the conjugate endpoints $1,\infty$, Hölder follows by the supremum bound, and Minkowski follows by summing or taking suprema of scalar triangle inequalities.
