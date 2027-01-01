# Chapter 11 · Example B.

**Label:** Example B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L110-L148)

**Status:** Solved

For $1<p<\infty$ let $q=p/(p-1)$. If neither vector vanishes, apply (3) to $u_i=|\alpha_i|/\|a\|_p$ and $v_i=|\beta_i|/\|b\|_q$. Summation gives $\sum_i u_iv_i\le1/p+1/q=1$, proving Hölder after multiplication. A zero vector makes both sides zero. For the endpoint exponents the estimate follows by bounding every entry of one vector by its maximum.

Put $c_i=|\alpha_i+\beta_i|$ and $C=(\sum_i c_i^p)^{1/p}$. Then $C^p\le\sum_i(|\alpha_i|+|\beta_i|)c_i^{p-1}\le(\|a\|_p+\|b\|_p)C^{p-1}$ by Hölder, because $(p-1)q=p$. Divide if $C>0$, and otherwise the conclusion is immediate. At $p=1$ sum the scalar triangle inequalities, and at infinity take their maximum. Definiteness and absolute homogeneity follow directly from the formulas.

For finite $p\ge1$, $\|x\|_\infty\le\|x\|_p\le n^{1/p}\|x\|_\infty$. A finite maximum of coordinate differences tends to zero exactly when each difference tends to zero. These bounds establish coordinatewise convergence and equivalence with the product topology for all the stated norms.
