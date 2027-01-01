# 9.4

**Label:** 9.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch09-s03-ex01-exercises.tex#L48)

## Solution

**(a)** Set $\pi=\zeta_p-1$, with $v_\pi(p)=p-1$. In the binomial expansion of $f$, the coefficient of $X^j$ for $2\le j<p$ has valuation $(p-1)+j-p=j-1\ge1$. The leading coefficient is one and the linear coefficient is $p/\pi^{p-1}$. Evaluating at one gives zero because $(1+\pi)^p=1$. Thus $p/\pi^{p-1}\equiv-1\pmod\pi$.

**(b)** More generally put $u=\zeta_{p^n}-1$ and $e=\phi(p^n)$. The term of degree $j$ in $\log_p(1+u)$ has $u$-valuation $j-e v_p(j)$. For a fixed $v_p(j)=k$ the least value occurs uniquely at $j=p^k$. The difference between successive minima $p^k-ek$ is $(p-1)p^k-e$, so the global minimum is attained exactly at $p^{n-1}$ and $p^n$. The logarithm vanishes because $1+u$ is torsion. Dividing the sum by its first minimal term and reducing modulo $u$ therefore gives $1+u^e/p\equiv0\pmod u$ for odd $p$. At two the possible sign difference disappears in characteristic two. Taking inverses gives $p/u^e\equiv-1\pmod u$, including the original case $n=1$.

**(c)** The minimal polynomial of $u$ is $g(X)=\Phi_{p^n}(1+X)$, Eisenstein of degree $e$ by Exercise 1.1. Its constant term is $p$, all intermediate coefficients are divisible by $p$, and its leading coefficient is one. Consequently $0=g(u)\equiv p+u^e\pmod{u^{e+1}}$. Division by $u^e$ proves the same congruence. For $n=1$ this polynomial is $((1+X)^p-1)/X$ and the modulus before division is $u^p$.
