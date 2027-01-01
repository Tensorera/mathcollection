# 18 THE PRIME NUMBER THEOREM

**Label:** §18 — Mellin rearrangement and the consequence for zeros

**Status:** Solved

[Source, lines 151–172](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch17-s18-the-prime-number-theorem.tex#L151-L172)

For $\sigma=\Re s>1$, write $n^{-s}=s\int_n^\infty x^{-s-1}\,dx$. The sum of the absolute integrals after multiplication by $\Lambda(n)$ is $|s|\sum_n\Lambda(n)n^{-\sigma}/\sigma<\infty$, so exchanging the sum and integral gives

$$-\frac{\zeta'(s)}{\zeta(s)}=s\int_1^\infty\psi(x)x^{-s-1}\,dx=\frac{s}{s-1}+s\int_1^\infty(\psi(x)-x)x^{-s-1}\,dx.$$

If $\psi(x)-x=O(x^\alpha)$ with $\alpha<1$, the last integral converges locally uniformly for $\sigma>\alpha$ by comparison on compact subsets with $x^{-1-\delta}$ for some $\delta>0$. It is holomorphic there. The continued logarithmic derivative has no possible pole there except at 1. A zero of multiplicity $m$ would give a pole of residue $-m$, so no zero lies to the right of $\alpha$.
