# Chapter 17 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L81)

**Status:** Solved

The finite and sigma-finite cases admit a common proof. Choose $F_n\uparrow X$ of finite measure, taking $F_n=X$ in the finite case. Put $A_n=F_n\cap\{|g|\le n\}$ and $g_n=g\chi_{A_n}$. Each $g_n$ is bounded with finite-measure support. The functional $T_nf=\int fg_n\,d\mu$ has norm $\|g_n\|_q$. For $1<p<\infty$ this follows from Hölder and the test $\overline{g_n}|g_n|^{q-2}$, assigned zero at zero. For $p=\infty$ use the phase $\overline{g_n}/|g_n|$ on its nonzero set. For $p=1$, normalized indicators of positive-measure sets where $|g_n|$ is within $\varepsilon$ of its essential supremum, multiplied by the conjugate phase, give the reverse bound. The zero case is immediate.

For each $f\in L_p$, the hypothesis gives $\sup_n|T_nf|\le\int|fg|\,d\mu<\infty$. Uniform boundedness on the Banach space $L_p$ gives $\sup_n\|g_n\|_q=C<\infty$. For finite $q$, monotone convergence of $|g_n|^q$ yields $\int|g|^q\,d\mu\le C^q$. For $q=\infty$, the inequalities $|g_n|\le C$ outside countably many null sets give $|g|\le C$ almost everywhere by exhaustion. Hence $g\in L_q$ for every stated exponent.
