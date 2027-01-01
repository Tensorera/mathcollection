# §15.2. Thaine's Theorem

**Label:** Section 15.2, verification of the homomorphism φλ

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch15-s02-thaine-s-theorem.tex#L242)

## Solution

Use the fixed prime $\lambda$ and primitive residue generator $s$ of the section. For $\delta\in C'$ and $\sigma\in\Delta$, the defining congruence is $s^{r_\sigma(\delta)}\equiv\sigma(\delta)\pmod\lambda$. Since the residue group is cyclic of order $\ell-1$, the exponent is unique modulo $\ell-1$ and therefore modulo $p^n$, which divides $\ell-1$.

Multiplication of the residue congruences gives $r_\sigma(\delta_1\delta_2)=r_\sigma(\delta_1)+r_\sigma(\delta_2)$ modulo $p^n$. In particular the coefficients for a $p^n$th power are all zero. Thus $\phi_\lambda(\delta)=\sum_\sigma r_\sigma(\delta)\sigma^{-1}$ is a well-defined additive map from the multiplicative quotient $C'/C'^{p^n}$.

For $\tau\in\Delta$ we have $r_\sigma(\tau\delta)=r_{\sigma\tau}(\delta)$. Changing variables to $\rho=\sigma\tau$ gives

$$\phi_\lambda(\tau\delta)=\sum_\rho r_\rho(\delta)\tau\rho^{-1}=\tau\phi_\lambda(\delta).$$

Both modules are killed by $p^n$, so integer linearity extends to $\mathbb Z_p$-linearity by reduction modulo $p^n$. This proves the required $\mathbb Z_p[\Delta]$-linearity and in particular compatibility with each idempotent projection.
