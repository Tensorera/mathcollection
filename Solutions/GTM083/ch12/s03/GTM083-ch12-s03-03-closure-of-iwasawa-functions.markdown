# 12.3

**Label:** 12.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s03-ex01-exercises.tex#L29)

## Solution

**(a)** The chosen generator $\kappa_0$ identifies $\mathbb Z_p$ with the principal-unit group $1+p\mathbb Z_p$ for odd $p$, or $1+4\mathbb Z_2$ at two. Thus $u=\kappa_0^a$ for $a=\log_p u/\log_p\kappa_0\in\mathbb Z_p$. Set $h(T)=(1+T)^a=\sum_{j\ge0}\binom ajT^j$. The binomial coefficients are integral by continuity from nonnegative integral exponents. Evaluating gives $h(\kappa_0^s-1)=u^s$.

**(b)** Write $h_n(T)=\sum_{j\ge0}a_{nj}T^j$ and $t_s=\kappa_0^s-1$. The constant coefficients are Cauchy by evaluation at zero. Assume inductively that the coefficients through degree $j-1$ are Cauchy. Given $\epsilon>0$, choose $s\ne0$ with $0<|t_s|_p<\epsilon$, possible by taking $s$ to be a large power of $p$. For sufficiently large $m,n$, uniform Cauchyness and the induction hypothesis give

$$\left|h_m(t_s)-h_n(t_s)-\sum_{k<j}(a_{mk}-a_{nk})t_s^k\right|_p<\epsilon |t_s|_p^j.$$

After division by $t_s^j$ the tail beyond its constant term has absolute value at most $|t_s|_p$, because the coefficients are integral. Thus $|a_{mj}-a_{nj}|_p<\epsilon$. This completes the induction. Let $a_j=\lim_n a_{nj}\in\mathcal O$ and $h=\sum_j a_jT^j$. Since $\sup_s|t_s|_p\le|\kappa_0-1|_p<1$, the tails of all these series are uniformly small. Convergence of finitely many coefficients then gives uniform convergence to $h(t_s)$.

**(c)** By (a), finite $\mathcal O$-linear combinations of the exponentials are Iwasawa functions, and (b) shows their uniform closure is still contained in the Iwasawa functions. Conversely truncate $h(T)$ at degree $N$. The polynomials converge uniformly after substitution of $t_s$ by the same tail estimate. Every monomial $(\kappa_0^s-1)^j$ expands into an integral linear combination of $(\kappa_0^k)^s$, $0\le k\le j$. Thus each truncation belongs to the indicated span, proving equality of the closure with the Iwasawa functions.

## Source note

The span here is over the coefficient ring $\mathcal O$ appropriate to integral Iwasawa functions. At two the principal units used for analytic exponentiation are $1+4\mathbb Z_2$, as in part (a).
