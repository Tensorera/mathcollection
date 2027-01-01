# Chapter IV, §1 — independence of Sobolev norms

**Label:** Chapter IV, §1 — independence of Sobolev norms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L63)

Use componentwise Sobolev norms on local coordinate columns. Given two finite systems of charts, frames and subordinate partitions, insert the first partition into each localized expression of the second system. Each resulting term is supported in a compact subset of an overlap. There it is obtained from a first-system column by a coordinate diffeomorphism, multiplication by a cutoff and multiplication by a smooth transition matrix. Auxiliary cutoffs equal to one on the relevant compact sets allow all operations to be performed with compact support.

For a nonnegative integer $m$, the chain rule and Leibniz rule express every derivative through order $m$ as a finite sum of derivatives of the input through order $m$, composed with the coordinate map and multiplied by bounded smooth coefficients. The change-of-variables Jacobians are bounded above and away from zero on the compact supports. The derivative characterization therefore bounds the second norm by a constant times the first. Reverse the systems to obtain equivalence.

For negative integers use duality on Euclidean Sobolev spaces. The transposes of these localized maps consist of inverse coordinate changes, smooth matrix factors and Jacobian factors, so the positive-order estimates give the negative-order bounds. For intermediate real orders use the Hilbert-scale interpolation identity $[H^a(\mathbf R^n),H^b(\mathbf R^n)]_\theta=H^{(1-\theta)a+\theta b}$, which follows by Fourier transformation and interpolation of weighted $L^2$ spaces. Finite summation yields equivalence for all the orders in the source.

At order zero the metric matrices and density are uniformly comparable to Euclidean ones on each localized support. The partition identity and triangle inequality give the reverse bound. Finally the sum of local norms is equivalent to the square root of their squared sum, which supplies a Hilbert norm on the completion.
