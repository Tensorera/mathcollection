# Chapter 17 · Theorem 17.14.

**Label:** Theorem 17.14.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L765-L799)

**Status:** Solved

For $\Sigma=\sum_i\chi_{A_i}v_i$ with all $A_i$ of finite measure, define $L_0\Sigma=\sum_i\mu(A_i)v_i$. Refine the sets of any two representations into the finite disjoint partition of their union obtained from all Boolean membership patterns. On each cell, each representation has a constant value, equal to the sum of its coefficients active there. Finite additivity of measure rewrites either proposed integral as the sum over cells of measure times that value. Equal mappings almost everywhere have equal values on every positive-measure cell. Thus $L_0$ is well-defined on classes, and the same refinement for two different mappings proves linearity.

Using a disjoint representation gives $\|L_0\Sigma\|\le\sum_i\mu(A_i)\|v_i\|=\|\Sigma\|_1$. For any $\Phi\in L_1(X;E)$ choose simple integrable $\Sigma_n\to\Phi$ in norm by Proposition 17.13. The bound makes $L_0\Sigma_n$ Cauchy in the Banach space $E$. Its limit is independent of the approximating sequence by the same bound. This defines a linear contraction $L$ satisfying $L(\chi_Av)=\mu(A)v$. Every bounded linear map satisfying that identity agrees with $L_0$ on the dense simple mappings and therefore with $L$ everywhere.
