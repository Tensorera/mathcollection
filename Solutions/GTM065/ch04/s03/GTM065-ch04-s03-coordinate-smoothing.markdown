# Theorem 3.9 — smoothing remainder and zero principal symbol

**Label:** Theorem 3.9 — smoothing remainder and zero principal symbol

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L379) · [Vanishing symbol](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L411)

The cutoff $\chi_2$ vanishes near $y=w$. Since $F$ is injective, $F(y)-F(w)\ne0$ wherever the off-diagonal term survives. Proposition 3.11 therefore makes the kernel $K(F(y),F(y)-F(w))$ smooth there. Multiplication by $\chi_2$, the Jacobian and the compact input and output cutoffs gives a smooth compactly supported kernel $W_2(y,w)$, with the Fourier normalization absorbed in it.

The symbol representing $v\mapsto\int W_2(y,w)v(w)dw$ under (3.4) is $q_2(y,\eta)=\int e^{i(w-y)\cdot\eta}W_2(y,w)dw$. Integration by parts in $w$ arbitrarily often gives $|\partial_y^\beta\partial_\eta^\alpha q_2|\le C_{N\alpha\beta}(1+|\eta|)^{-N}$ for every $N$. Thus $q_2$ belongs to every symbol order and $\lambda^{-m}q_2(y,\lambda\eta)\to0$ for $\eta\ne0$ by choosing $N>-m$. It contributes nothing to the principal symbol.

The sign and external exponential near lines 405–410 should be interpreted using Fourier inversion in (3.4). Factoring out $e^{iy\cdot\eta}$ leaves the phase $(w-y)\cdot\eta$ in the kernel symbol.
