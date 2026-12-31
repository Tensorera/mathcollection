# Corollary 28.13 — The omitted chain construction for a small starting model

**Label:** Corollary 28.13

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L234)

**Status:** Solved

Suppose $\kappa$ is strongly inaccessible and $|A|,|\operatorname{Fmla}_L|<\kappa$. Set $A_0=A$. For $\alpha<\kappa$ put $\mu_\alpha=\max(\aleph_0,|A_\alpha|,|\operatorname{Fmla}_L|,|\alpha|)$. Apply 28.12 to obtain $A_{\alpha+1}\succcurlyeq A_\alpha$ of size $2^{\mu_\alpha}$ which is $\mu_\alpha^+$-saturated. At limit stages take unions. Each stage before $\kappa$ has size below $\kappa$, by the strong limit property at successors and regularity at limits. The final elementary union has size $\kappa$, since the stage sizes are unbounded there and there are only $\kappa$ stages.

Any set $X$ of fewer than $\kappa$ parameters is contained in some $A_\alpha$ by regularity. Finite realizability over the union transfers to $A_{\alpha+1}$ by elementarity, and $|X|\le\mu_\alpha$. Saturation there gives a witness, which remains a witness in the final union. This proves $\kappa$-saturation.
