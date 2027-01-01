# Chapter V, §7 — Completeness of the Witt fraction field

**Label:** Chapter V, §7, verification of completeness of the Witt fraction field

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex05-exercises.tex#L76)

**Status:** Solved

Write $W=\mathfrak W(\Delta)$, with $\mathfrak N_m=p^mW$ by perfectness and the Witt shift formula. Every nonzero fraction is $p^k u$ with $u\in W^\times$. Products add exponents, and factoring out the lesser exponent in a sum proves the minimum inequality for orders. Thus $|p^ku|=p^{-k}$ defines the asserted valuation.

For a Cauchy sequence $x_n$ in the fraction field, a tail satisfies $|x_n-x_N|\le1$, so it is bounded by $\max(1,|x_N|)$. Multiply that tail by a fixed $p^r$ to obtain a Cauchy sequence $y_n$ in $W$. For each $m$ the differences eventually lie in $p^mW$, so $\pi_m(y_n)$ stabilizes. The stabilized vectors are compatible, hence define $y\in W$. Then $y_n-y\in p^mW$ eventually for each $m$, proving $y_n\to y$ and $x_n\to p^{-r}y$. This uses the fixed-length convergence condition at line 62.
