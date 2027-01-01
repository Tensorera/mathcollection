# Remarks after Theorem 10.1 (4)

**Label:** Remarks after Theorem 10.1 (4)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L56)

The excerpt does not specify the hypotheses of Derriennic's cited special case. The following establishes a reduction to the formulation for integrable subadditive functions with a linear lower bound.

For $R\geq1$ put $f_n^{(R)}=\max(f_n,-nR)$. The elementary inequality $\max(a+b,c+d)\leq\max(a,c)+\max(b,d)$ proves subadditivity. Each truncation is integrable by Remark (1). Suppose the theorem holds for these truncated sequences, with limits $g_R$. Since $f_n^{(R)}/n=\max(f_n/n,-R)$, simultaneous convergence for integer $R$ implies convergence of $f_n/n$ to $g=\inf_R g_R$, possibly $-\infty$. Indeed if some $g_R>-R$ then eventually that truncation is inactive. Otherwise every truncation limit is $-R$, forcing divergence to $-\infty$. Also $g_R\downarrow g$ and $g_R\leq g_1$, so monotone convergence applied to $g_1-g_R$ gives $\int g=\inf_R\int g_R$. Interchanging the two infima and using the same monotone argument for each $n$ yields $\int g=\inf_n n^{-1}\int f_n$. Invariance and integrability of the positive part follow from the truncated limits. The precise identification with the externally cited special case is not verified by the supplied text.
