# Chapter 19 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L375-L391)

**Status:** Solved

Absolute summability of every expansion makes $Tx=(\alpha_\gamma(x)\|x_\gamma\|)_\gamma$ an element of $\ell_1(\Gamma)$. The coefficient functionals are linear and continuous by R. Thus $T$ is linear, and $\|x\|\le\sum_\gamma|\alpha_\gamma(x)|\|x_\gamma\|=\|Tx\|_1$ gives injectivity.

For $b\in\ell_1(\Gamma)$ the family $b_\gamma x_\gamma/\|x_\gamma\|$ is absolutely summable since its norms sum to $\|b\|_1$. Completeness supplies its sum $x$. Uniqueness of the indexed expansion gives $\alpha_\gamma(x)=b_\gamma/\|x_\gamma\|$, hence $Tx=b$. This also proves $\|T^{-1}\|\le1$.

If $x_k\to x$ in $E$ and $Tx_k\to b$ in $\ell_1(\Gamma)$, coordinate continuity gives $b_\gamma=\lim_k\alpha_\gamma(x_k)\|x_\gamma\|=\alpha_\gamma(x)\|x_\gamma\|$ for every $\gamma$. Hence the graph is closed. Both spaces are Banach, so the closed graph theorem gives boundedness of $T$. This proves the equivalence with $\ell_1(\Gamma)$.

Conversely, an isomorphism $U:\ell_1(\Gamma)\to E$ carries the canonical indexed basis to an absolute basis. Indeed for $x=Ub$ the expansion $\sum_\gamma b_\gamma Ue_\gamma$ has total norm sum at most $\|U\|\|b\|_1$, and applying $U^{-1}$ gives uniqueness. In a separable infinite-dimensional space T makes $\Gamma$ countably infinite, yielding the stated equivalence with $\ell_1$. The source's last sentence needs the infinite-dimensional qualification if finite indexed bases are allowed. Every finite-dimensional space admits an absolute basis and is equivalent to $\ell_1^d$ for its dimension $d$, whereas it cannot be equivalent to infinite-dimensional $\ell_1$.
