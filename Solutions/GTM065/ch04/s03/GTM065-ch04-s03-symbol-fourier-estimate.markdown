# Theorem 3.4 — equations (3.6)–(3.7)

**Label:** Theorem 3.4 — equations (3.6)–(3.7)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L130)

Let $\hat p(\zeta,\eta)$ denote the Fourier transform in $x$ alone, with factor $(2\pi)^{-n}$. Taking the Fourier transform of (3.4) in its output variable and interchanging integrations gives $\widehat{L(p)u}(\xi)=\int\hat p(\xi-\eta,\eta)\hat u(\eta)d\eta$. Fubini applies for test input since the symbol has a fixed compact $x$ support, grows at most polynomially in $\eta$ and $\hat u$ is rapidly decreasing.

Extend the symbol by zero in $x$ outside its compact support. Integration by parts gives $(1+|\zeta|^2)^N\hat p(\zeta,\eta)=\widehat{(1-\Delta_x)^Np}(\zeta,\eta)$. The right member is bounded by the $L^1_x$ norm of the differentiated symbol times $(2\pi)^{-n}$. The support is fixed and the finitely many $x$ derivatives obey order-$m$ bounds. Consequently $|\hat p(\zeta,\eta)|\le C_N(1+|\zeta|^2)^{-N}(1+|\eta|^2)^{m/2}$, proving (3.7) for every nonnegative integer $N$.
