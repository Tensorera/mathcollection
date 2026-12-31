# Chapter 5 · O. (The Cauchy-Goursat Theorem and Cauchy Integral Formula: The General Case)

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L275-L297)

**Status:** Solved

**(i)** By hypothesis $\mathbb C\setminus U$ lies in the zero set $V$ of the winding number. Thus the function $h$ of [Problem N](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L257-L270) is entire. Outside a sufficiently large disk the winding number is zero, so the second formula applies. If $W\subseteq\{|\zeta|\le R\}$, $M=\max_W|f|$ and $L$ is the sum of the arc lengths, then for $|\lambda|>R$,

```math
|h(\lambda)|\le\frac{LM}{2\pi(|\lambda|-R)}.
```

Hence $h$ tends to zero at infinity. Being bounded on compact disks too, it is identically zero by Liouville's theorem. Expanding its first formula for $\lambda\in U\setminus W$ now yields $w_\gamma(\lambda)f(\lambda)=(2\pi i)^{-1}\int_\gamma f(\zeta)/(\zeta-\lambda)\,d\zeta$.

Give both circles their standard counterclockwise orientations and take the outer circle plus the reverse of the inner one. Their winding difference is one in the annulus and zero outside its closure. Thus the hypothesis holds on the given domain containing the closed annulus. The general formula gives exactly the asserted difference of the two circle integrals.

**(ii)** If the formal sum is empty the conclusion is immediate. Otherwise the compact range $W$ cannot equal the nonempty open set $U$, because no nonempty open subset of $\mathbb C$ is compact. Choose $a\in U\setminus W$ and apply (i) at $a$ to the locally analytic function $g(\zeta)=(\zeta-a)f(\zeta)$. The left side is zero because $g(a)=0$, while on $W$ the quotient $g(\zeta)/(\zeta-a)$ equals $f(\zeta)$. Multiplication by $2\pi i$ proves $\int_\gamma f(\zeta)\,d\zeta=0$.
