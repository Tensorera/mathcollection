# Appendix A.3, Theorem A12 proof

**Label:** Appendix A.3, Theorem A12 proof

**Status:** Solved

[Proof left to the reader](../../../../ConvertedLatex%28EN%29/GTM068/chapters/back01-s04-a-3-measurable-functions-and-sets.tex#L34) · [Theorem A12](../../../../ConvertedLatex%28EN%29/GTM068/chapters/back01-s04-a-3-measurable-functions-and-sets.tex#L22)

For a measurable $M$, the complementary indicator is $1-\chi_M$, hence measurable. Finite intersections have indicators equal to products, and finite unions follow by complementation. The indicators of the finite initial unions increase pointwise to the indicator of the countable union. Theorem A11(b) gives its measurability. Countable intersections follow by De Morgan's law.

Suppose the $M_n$ are disjoint and put $U_N=\bigcup_{n\leq N}M_n$, $U=\bigcup_nM_n$. If some $M_n$ has infinite measure, $U$ also has infinite measure. Indeed an integrable $\chi_U$ would dominate $\chi_{M_n}$, implying its integrability. Otherwise every $\chi_{U_N}=\sum_{n\leq N}\chi_{M_n}$ is integrable with integral $s_N=\sum_{n\leq N}\rho(M_n)$. If the partial sums are bounded, monotone convergence gives integrability of $\chi_U$ and integral $\lim s_N$. If they are unbounded, integrability of $\chi_U$ would bound all $s_N$ by $\int\chi_U$, a contradiction. Thus countable additivity holds also when the sum is infinite.

Finally let $M_n$ decrease with $\rho(M_1)<\infty$. Their indicators converge pointwise to $\chi_{\cap_n M_n}$ and are dominated by the integrable function $\chi_{M_1}$. Dominated convergence gives $\rho(\bigcap_nM_n)=\lim_n\rho(M_n)$. This last argument explains why finiteness of the initial measure is required.
