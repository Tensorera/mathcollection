# Chapter IV, §1, embedded verification of rearrangement of convergent series

**Label:** Chapter IV, §1, embedded verification of rearrangement of convergent series

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s01-elementary-functions.tex#L156)

**Status:** Solved

Let $\sum_{n\ge0}u_n=S$ in $\Omega$ and let $\sigma$ be any permutation of the nonnegative integers. Given $\varepsilon>0$, choose $N$ such that $|u_n|_p<\varepsilon/2$ for $n>N$ and $|S-\sum_{n=0}^Nu_n|_p<\varepsilon/2$. Every sufficiently long rearranged partial sum contains all terms indexed $0,\ldots,N$. Its remaining terms form a finite sum of norm at most $\varepsilon/2$ by the strong triangle inequality. Thus its distance from $S$ is at most $\varepsilon/2$. This proves convergence to the same limit.

For the logarithm expansion on line 156 one must also justify splitting each term into monomials. Put $\rho=\max(|x|_p,|y|_p)<1$. Every monomial contribution in $(x+y+xy)^n/n$, including its multinomial coefficient, has norm at most $|1/n|_p\rho^n\le n\rho^n\to0$. There are only finitely many contributions for each $n$, so only finitely many exceed any fixed positive threshold. The same finite-tail argument permits arbitrary regrouping. Each fixed bidegree receives contributions from finitely many $n$, because the total degree is at least $n$. Thus collecting formal coefficients is legitimate after substitution.
