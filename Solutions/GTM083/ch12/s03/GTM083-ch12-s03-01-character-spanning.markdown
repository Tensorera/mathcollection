# 12.1

**Label:** 12.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s03-ex01-exercises.tex#L5)

## Solution

A locally constant function on the compact group $X=\Delta\times\Gamma$ factors through some finite quotient $G_n=\Delta\times\Gamma_n$, by compactness and the neighborhood basis given by kernels of the projections. Every character of $G_n$ is a product $\theta\psi$, with $\theta\in\widehat\Delta$ and $\psi$ of the second kind.

Over a characteristic-zero field containing the character values, orthogonality gives for each $a\in G_n$

$$\mathbf1_{\{a\}}(x)=\frac1{|G_n|}\sum_{\theta,\psi}(\theta\psi)(a)^{-1}(\theta\psi)(x).$$

These indicators span the functions on $G_n$, and their pullbacks span the step functions of level $n$. Taking the union over $n$ proves the spanning assertion. If coefficients were initially in a smaller field, extend scalars for this calculation.

A measure integrating every $\theta\psi$ to zero therefore integrates every characteristic function of a cylinder to zero. Those integrals are precisely its finite-level values, so the measure is zero, proving Corollary 12.6.
