# 15.5.5(a)

**Label:** 15.5.5(a)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L169-L175)

Put $E_N=E\cap[0,N]$, $m=|E_N|$ and $P_N(x)=\sum_{j\in E_N}e^{ijx}$. Since $E\in\Lambda(2s)$ and $s>1$, 15.5.2 gives $\|P_N\|_{2s}\leq C\sqrt m$. The coefficient of $P_N^s$ at $n$ counts the ordered representations by $s$ elements of $E_N$. For $0\leq n\leq N$ all summands in any representation from $E$ lie in $E_N$, by nonnegativity. Hence Parseval gives

```math
\sum_{n=0}^Nr_s(n,E)^2\leq\|P_N\|_{2s}^{2s}\leq C^{2s}m^s.
```

On the other hand $P_N^s$ has $m^s$ as the sum of its nonnegative coefficients, supported in $[0,sN]$. Cauchy–Schwarz gives $m^{2s}\leq(sN+1)\|P_N\|_{2s}^{2s}\leq(sN+1)C^{2s}m^s$. If $m>0$ it follows that $m^s\leq C^{2s}(sN+1)$, and the zero case is automatic. Substitution proves the required finite limsup. If representations are counted without order instead, the counts differ by factors at most $s!$, which leaves the conclusion unchanged.
