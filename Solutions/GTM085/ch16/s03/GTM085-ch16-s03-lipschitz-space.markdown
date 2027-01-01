# 16.3.9 (the Lipschitz space and its norm)

**Label:** 16.3.9 (the Lipschitz space and its norm)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L322)

There is a qualification needed in (16.3.19). The hypotheses control $\omega$ only near zero. Use the supremum over $0<|a|<\delta$ with $\omega(a)\geq c|a|$ there, or assume additionally that $\omega$ is bounded below by a positive constant away from every neighborhood of zero on the circle. Otherwise take $\omega(a)=|a|$ near zero and $\omega(\pi)=0$. Then $e_1$ satisfies the local condition but the displayed global quotient is infinite or undefined.

With the local supremum, the formula is a norm by the triangle inequality and its supremum-norm term. A Cauchy sequence $g_j$ converges uniformly to some $g\in C$. Passing to the uniform limit in $\|T_a(g_j-g_k)-(g_j-g_k)\|_\infty\leq\varepsilon\omega(a)$ for each allowed $a$ shows convergence in the Lipschitz norm and membership of $g$. Thus the space is complete.

Smooth functions belong because $\|T_ag-g\|_\infty\leq|a|\|g'\|_\infty$. Norm convergence implies distributional convergence. Translations are isometries, and $\|t*g\|_\omega\leq\|t\|_1\|g\|_\omega$ follows by commuting the difference with convolution. These verify the standing hypotheses. With the extra lower bound away from zero the full supremum gives an equivalent norm.
