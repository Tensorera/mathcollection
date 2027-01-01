# 5.16

**Label:** 5.16

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L122)

## Solution

**(a)** Put $\eta=\chi\omega^{-1}$ as a primitive character. It is odd. Interpolation gives $L_p(0,\chi)=-(1-\eta(p))B_{1,\eta}$. The functional equation for the complex odd character and nonvanishing of $L(1,\bar\eta)$ imply $B_{1,\eta}=-L(0,\eta)\ne0$. Thus the zero occurs exactly when $\eta(p)=1$.

**(b)** For odd $p$ choose primes $\ell\equiv3\pmod4$, distinct from $p$, using Dirichlet's theorem in residue classes modulo $4p$. Prescribe $\ell\bmod p$ so that $(-\ell/p)$ takes either desired sign. The quadratic character of discriminant $-\ell$ is odd and has precisely that value at $p$. At two choose $\ell=7$ and $3$, respectively, since the discriminants $-7,-3$ are congruent to $1,5$ modulo eight.

**(c)** Denote the two odd characters by $\eta_1,\eta_2$ and set $\chi_i=\eta_i\omega$. These are even and nontrivial, since $\eta_i$ is unramified at $p$ while $\omega$ is ramified there. By (a) their $p$-adic functions have different orders of vanishing at zero. By Corollary 5.30 both $L_p(1,\bar\chi_i)$ are nonzero. A putative equation $f(s)L_p(s,\chi_i)=h_{\chi_i}(s)g(s)L_p(1-s,\bar\chi_i)$ with analytic nonvanishing $h_{\chi_i}$ would force each order at zero to equal $\operatorname{ord}_0g-\operatorname{ord}_0f$. This contradicts the two different orders. The nonzero analytic functions $f,g$ have finite orders, so inserting common zeros cannot remove the obstruction.
