# 12.12.7(4)

**Label:** 12.12.7(4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s12-capacities-and-beurling-s-problem.tex#L149-L175) · [Closed-set capacity](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s12-capacities-and-beurling-s-problem.tex#L47-L60) · [Positive kernel energy](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s12-capacities-and-beurling-s-problem.tex#L192-L197)

First let $F\subset\bigcup_j U_j$ be compact with $U_j$ open. A finite subcover and a subordinate continuous partition of unity on $F$ give nonnegative functions $v_j$ summing to one on $F$, with each support compactly contained in its assigned $U_j$. Only finitely many are needed, and terms assigned to the same $U_j$ may be combined. For a probability measure $\mu$ on $F$ of finite energy put $\mu_j=v_j\mu$ and $m_j=\mu_j(1)$.

The nonnegative integral kernel in (12.12.13) gives $E_\alpha(\mu)\geq\sum_j E_\alpha(\mu_j)$. For $m_j>0$ normalize $\mu_j$ to a probability on its compact support. The capacity definition gives $E_\alpha(\mu_j)\geq m_j^2/c_{\alpha *}(U_j)$. In particular a zero-capacity term has zero mass. Cauchy–Schwarz now yields

```math
1=\left(\sum_jm_j\right)^2\leq\left(\sum_j c_{\alpha *}(U_j)\right)E_\alpha(\mu).
```

Taking the infimum of energies gives $c_\alpha(F)\leq\sum_jc_{\alpha *}(U_j)$, also true if no finite-energy probability exists. Taking the supremum over compact $F$ proves the corresponding inequality for $c_{\alpha *}(\bigcup_jU_j)$.

For arbitrary $E_j$, choose open $U_j\supset E_j$ with $c_{\alpha *}(U_j)\leq c_\alpha^*(E_j)+\varepsilon2^{-j}$ for $j\geq1$. The open union covers $\bigcup_jE_j$. The preceding inequality gives $c_\alpha^*(\bigcup_jE_j)\leq\sum_jc_\alpha^*(E_j)+\varepsilon$. Let $\varepsilon\downarrow0$. Monotonicity and nonnegativity follow directly from the defining suprema and infima.
