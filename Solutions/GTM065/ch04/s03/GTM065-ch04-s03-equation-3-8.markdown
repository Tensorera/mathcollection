# Equation (3.8) — oscillatory integral representation

**Label:** Equation (3.8) — oscillatory integral representation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L224)

Substitute $\hat u(\xi)=(2\pi)^{-n}\int e^{-iz\cdot\xi}u(z)dz$ into (3.4). Integrating in $z$ first gives $L(p)u(x)=(2\pi)^{-n}\iint e^{i(x-z)\cdot\xi}p(x,\xi)u(z)dz\,d\xi$. The inner integral equals $(2\pi)^n\hat u(\xi)$ times the factors independent of $z$, and rapid decay ensures the remaining integral converges.

For an order $m$ symbol the unintegrated double integral need not converge absolutely. Equivalently insert a cutoff $\chi(\xi/R)$ equal to one near zero. Each regularized integral is absolutely convergent. After the $z$ integration, dominated convergence as $R\to\infty$ recovers (3.4), including all derivatives on compact $x$ sets. This supplies the oscillatory interpretation needed for subsequent changes in integration order.
