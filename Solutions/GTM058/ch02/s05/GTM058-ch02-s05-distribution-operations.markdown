# Chapter II, §5, embedded verification of operations on distributions and measures

**Label:** Chapter II, §5, embedded verification of operations on distributions and measures

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch02-s05-measures-and-integration.tex#L10)

**Status:** Solved

For a disjoint finite union $U=\bigsqcup_i U_i$, additivity of $\mu,\nu$ gives $(c\mu+d\nu)(U)=\sum_i(c\mu+d\nu)(U_i)$ for all $c,d\in\mathbb Q_p$. If $\mu,\nu$ have uniform bounds $B,C$ on their values, the strong triangle inequality bounds the new values by $\max(|c|_pB,|d|_pC)$.

For $\alpha\in\mathbb Z_p^\times$, multiplication by $\alpha$ is a homeomorphism of $\mathbb Z_p$ and preserves disjoint unions. Thus $U\mapsto\mu(\alpha U)$ is additive on compact-opens, and any bound for $\mu$ remains valid. In particular the regularized difference in line 15 is a distribution.

The Dirac values are zero or one, so the Dirac distribution is bounded. For a Bernoulli distribution evaluate at $1+p^N\mathbb Z_p$ with $N\ge1$. Monicity gives $p^N\mu_{B,k}(1+(p^N))=p^{Nk}B_k(p^{-N})\to1$ since each lower-degree term contains a positive power of $p^N$. Hence the masses eventually have norm $p^N$, so none of these distributions is bounded.
