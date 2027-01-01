# 16.10.3 (the analytic projection at p = 1)

**Label:** 16.10.3 (the analytic projection at p = 1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s10-multipliers-of-weak-type-p-p.tex#L46)

The symbol $1_{\mathbb Z_+}$ gives $P_+=(I+iH+P_0)/2$, where $H$ is the Hilbert transform and $P_0$ projects onto constants. The weak $(1,1)$ estimate for $H$ and the strong $L^1$ bounds of the other two terms give weak $(1,1)$ for $P_+$. It cannot be strong $(1,1)$, because solving this identity for $H$ would make the Hilbert transform bounded on $L^1$, contrary to its nonmeasure kernel and the $L^1$ multiplier representation theorem.

The final claim at line 46 is false as printed. For $0<q<1$, the correct conclusion is a strong $(1,q)$ estimate. Indeed $F_N\to0$ almost everywhere for the Fejér kernels, and $\|F_N\|_q\to0$ by uniform integrability of $F_N^q$, since $\int_E F_N^q\leq m(E)^{1-q}$ by concavity and $\|F_N\|_1=1$. But $\Re P_+F_N=(F_N+1)/2\geq1/2$, so $\|P_+F_N\|_q\geq1/2$. Hence no bounded $(q,q)$ estimate can hold even on polynomial inputs.
