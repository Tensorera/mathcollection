# 9.5

**Label:** 9.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch09-s03-ex01-exercises.tex#L69)

## Solution

Let $R=\mathbb Z[\zeta]$, $\pi=1-\zeta$, so $(3)=(\pi)^2$. Assume a primitive solution with $m\ge1$ minimal and $3\nmid xyz$.

**(a)** Reduction modulo three gives $3\mid x+y$. Since $x+\zeta y=x+y-\pi y$ with $y$ a unit at $\pi$, this factor has $\pi$-valuation one, and likewise its conjugate. Thus $v_\pi(x+y)=6m-2$, equivalently $v_3(x+y)=3m-1$. A common prime of two distinct factors divides their difference and hence divides $\pi$ or $y$. The latter possibility away from $\pi$ would give a common divisor of $x,y$. Consequently after removing these exact powers of the prime above three the three factors are pairwise coprime and their product is a cube up to a unit. Unique factorization gives

$$x+y=\eta_0 3^{3m-1}\rho_0^3,\quad x+\zeta y=\eta_1(1-\zeta)\rho_1^3,\quad x+\zeta^2y=\eta_2(1-\zeta^2)\rho_2^3,$$

with the $\rho_i$ pairwise coprime and prime to $\pi$.

**(b)** Since $3m-1\ge2$, $(x+y)/\pi$ is divisible by three in $R$. Thus $(x+\zeta y)/\pi\equiv-y\pmod3$. Every cube $(s+t\zeta)^3$ is congruent to $s^3+t^3$ modulo three. The cube $\rho_1^3$ is a unit there, so $\eta_1$ is congruent to a rational integer modulo three. Among the six units $\pm1,\pm\zeta,\pm\zeta^2$ only $\pm1$ have that property, as is seen in the basis $1,\zeta$. Absorb this cube sign into $\rho_1$, and do the same for the conjugate factor.

**(c)** Conjugating the first equality and dividing gives $\eta_0/\bar\eta_0=(\bar\rho_0/\rho_0)^3$. A cube root in the field of a root of unity is itself a root of unity. The cubes of the six roots of unity are $\pm1$. Since $\eta_0/\bar\eta_0=\zeta^{2r}$ if $\eta_0=\pm\zeta^r$, we obtain $3\mid r$. Again absorb the sign.

**(d)** Now $\rho_0^3$ is rational. For $\rho_0=s+t\zeta$ the coefficient of $\zeta$ in its cube is $3st(s-t)$. Hence $s=t$ or $st=0$. In every case $\rho_0$ is an integer times a cube root of unity up to sign, so choose an integer representative without changing its cube.

**(e)** Write $\rho_1=a+b\zeta$. Any rational prime dividing both $a,b$ divides both coefficients of $(1-\zeta)\rho_1^3=x+\zeta y$, contrary to coprimality of $x,y$. Hence $(a,b)=1$, which also implies pairwise coprimality of $a,b,a-b$.

**(f), (g)** Expand $\rho_1^3=A+B\zeta$ with $A=a^3+b^3-3ab^2$ and $B=3ab(a-b)$. Multiplication by $1-\zeta$ gives $x=A+B$, $y=2B-A$. Thus $x+y=3B=9ab(a-b)$. Since $x+y\ne0$ by the original equation, all three factors are nonzero.

**(h)** Comparing with (a) gives $ab(a-b)=3^{3m-3}\rho_0^3$. Pairwise coprimality forces every prime other than three to occur to a multiple of three in each factor. At most one factor is divisible by three. If $m>1$ it has exact three-adic valuation $3m-3$ because $3\nmid\rho_0$. If $m=1$ none is divisible by three. Absorbing signs into cubes gives the required permutation of $a_1^3,b_1^3,3^{3m-3}c_1^3$, with $3\nmid a_1b_1c_1$.

**(i)** The identity $a-b-(a-b)=0$ now gives a sum of two signed cubes equal to $(\pm3^{m-1}c_1)^3$, with the other two bases prime to three. For $m>1$ this contradicts minimality of $m$. For $m=1$ all three bases are prime to three, whose cubes are $\pm1$ modulo nine. Two such residues cannot sum to a third. This finishes the descent.

## Source note

The exponent of three in part (a) must be $3m-1$, as follows from the valuation computation and the equation quoted in part (h). The TeX there displays $3^{m-1}$ as the exponent instead.
