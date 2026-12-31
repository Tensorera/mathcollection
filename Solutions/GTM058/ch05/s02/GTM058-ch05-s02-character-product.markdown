# Chapter V, §2, embedded verification of the formal character product

**Label:** Chapter V, §2, embedded verification of the formal character product

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch05-s02-characters-and-their-lifting.tex#L95) · [Specialization](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch05-s02-characters-and-their-lifting.tex#L124)

**Status:** Solved

Let $t^{p^s}=t$ and put $S=\sum_{j=0}^{s-1}t^{p^j}$. In the defining product for $F$, the exponent of $1+Y^{p^k}$ for $k\ge1$ is $(X^{p^k}-X^{p^{k-1}})/p^k$. The exponent in the product of the $s$ series $F(t^{p^j},Y)$ is therefore $p^{-k}\sum_{j=0}^{s-1}(t^{p^{j+k}}-t^{p^{j+k-1}})=0$ by periodicity. The exponent of $1+Y$ is $S$. Regrouping is valid coefficientwise since only finitely many factors affect any given degree, and formal binomial powers of the same base add their exponents. The product is $(1+Y)^S$.

For a Teichmüller lift $t$ of $a$, Frobenius fixes $S$ in the unramified extension, so $S\in\mathbb Z_p$ and its reduction is $\operatorname{Tr}a$. At $Y=\lambda=\varepsilon-1$ the integral coefficient expansion of $F$ converges for these $t$, since its coefficient of $X^n$ has valuation at least $n/(p-1)$. By continuity from integer powers, $(1+\lambda)^S=\varepsilon^{\operatorname{Tr}a}$. Thus the product is $\prod_{j=0}^{s-1}\Theta(t^{p^j})$. The final exponent printed at line 124 should be $p^{s-1}$, and in the general factor of $F$ the preceding Frobenius exponent is $p^{k-1}$ as indicated by the first factors.
