# XVII.2, Theorem 2.1, induction on the exponent

**Label:** XVII.2, Theorem 2.1, induction on the exponent

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch17-semisimple-lie-algebras.tex#L62-L64)

Put $A=\rho(x)-\gamma(x)I$ and $D_x=\operatorname{ad}x$. For every $z\in L$, $A\rho(z)=\rho(z)A+\rho(D_xz)$. Induction gives $A^m\rho(y)=\sum_{p=0}^m\binom mp\rho(D_x^py)A^{m-p}$. The base case is immediate. Multiplying on the left by $A$ and commuting it once past each coefficient yields the next formula by Pascal's identity.

For $v\in V_\gamma$ and fixed $x$, choose $r$ with $A^rv=0$. Nilpotence of $L$ supplies $s$ with $D_x^sy=0$. For $m\ge r+s-1$, every summand vanishes on $v$, either because $p\ge s$ or because $m-p\ge r$. Hence $\rho(y)v$ belongs to the generalized $\gamma(x)$-eigenspace for every $x$. This is exactly $\rho(y)v\in V_\gamma$.
