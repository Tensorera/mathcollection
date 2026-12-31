# 25.1.12. Theorem. The decomposition and finite-index argument.

**Label:** 25.1.12. Theorem. The decomposition and finite-index argument.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s25-on-algebraic-integers.tex#L205)

**Status:** Solved

Maximal real independence implies $A\subseteq\operatorname{span}_{\mathbf R}\{a_i\}$. For $x=\sum_i c_i a_i$ use the ordinary floor function, including for negative coefficients, to set $x_1=\sum_i\lfloor c_i\rfloor a_i$ and $x_2=\sum_i(c_i-\lfloor c_i\rfloor)a_i$. Then $x_1\in A_1$ and $x_2\in A\cap A_2$. The bound $\|x_2\|\le\sum_i\|a_i\|$ makes the latter intersection finite by discreteness. It contains a representative of every coset of $A_1$, so $q=[A:A_1]$ is finite.

Lagrange's theorem on $A/A_1$ gives $qx\in A_1$ for all $x\in A$. Dividing in the real vector space yields $A\subseteq\sum_i\mathbf Z(a_i/q)$. This is free abelian of rank $m$ because the $a_i$ are real-linearly independent. Its subgroup $A$ is therefore free abelian of rank at most $m$, and the inclusion $A_1\subseteq A$ makes the rank exactly $m$. The same reasoning works with empty basis when $A=0$.
