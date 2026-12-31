# Theorem 18.37. — Large regular ultrapowers

**Label:** Theorem 18.37.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L566)

**Status:** Solved

Choose a regularizing family $E\subseteq F$ of cardinality $|I|$. Each $H_i=\{e\in E:i\in e\}$ is finite, since otherwise $i$ would lie in the intersection of an infinite subfamily. Choose an injection $u_i:\mathcal P(H_i)\to A$, possible because $A$ is infinite. For $X\subseteq E$ let $g_X(i)=u_i(X\cap H_i)$.

If $X\ne Y$, choose $e\in X\triangle Y$. For every $i\in e$, the two subsets of $H_i$ differ at $e$, so $g_X(i)\ne g_Y(i)$. Their disagreement set contains $e\in F$, and hence their agreement set cannot belong to $F$. Thus $X\mapsto[g_X]$ injects $\mathcal P(E)$ into the ultrapower, giving the bound $2^{|I|}$.

For the subsequent cardinality observation, if $\aleph_0\le |A|\le|I|=\kappa$, then $2^\kappa\le |A|^\kappa\le(2^\kappa)^\kappa=2^\kappa$. In this case the lower bound is attained.
