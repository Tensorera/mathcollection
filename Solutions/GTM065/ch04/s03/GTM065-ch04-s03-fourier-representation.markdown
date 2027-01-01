# Equation (3.1) — Fourier representation of a differential operator

**Label:** Equation (3.1) — Fourier representation of a differential operator

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L11)

Extend $u\in C_c^\infty(U)$ by zero to $\mathbf R^n$. Its Fourier transform with the printed normalization is rapidly decreasing and $u(x)=\int e^{ix\cdot\xi}\hat u(\xi)d\xi$. Since $D_j=-i\partial_{x_j}$ sends the exponential to $\xi_j$ times that exponential, dominated differentiation gives $D^\alpha u(x)=\int e^{ix\cdot\xi}\xi^\alpha\hat u(\xi)d\xi$.

For $p(x,\xi)=\sum_{|\alpha|\le m}a_\alpha(x)\xi^\alpha$ multiply by each $a_\alpha(x)$ and sum the finitely many integrals. This yields (3.1). The coefficients stay outside the differentiations, as required for the representation with coefficients on the left. Rapid decay justifies each differentiation and the integral on every compact subset of $U$.
