# Proposition 2.8 — existence of the formal adjoint

**Label:** Proposition 2.8 — existence of the formal adjoint

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s02-differential-operators.tex#L185)

Use the source convention $D^\alpha=(-i)^{|\alpha|}\partial^\alpha$. In local frames write $L=\sum_{|\alpha|\le k}C_\alpha D^\alpha$, let $H_E,H_F$ be the two Hermitian matrices, and write the density as $\rho\,dx$. For compactly supported columns $u,v$, integration by parts makes each $D^\alpha$ formally self-adjoint for the ordinary Lebesgue pairing, because complex conjugation supplies the factor cancelling the integration sign. Therefore

$L^*v=(\rho H_E)^{-1}\sum_{|\alpha|\le k}D^\alpha(\rho C_\alpha^*H_Fv)$.

Applying the product rule produces a differential operator of order at most $k$ with smooth coefficients. Two local formulas agree on overlaps since their difference pairs to zero with every compactly supported test section there. They consequently glue to a global operator. A subordinate partition of unity applied to the test section in the first slot gives the global adjoint identity on a compact manifold, or on compactly supported sections generally. There are no boundary terms in this setting. The duplicated metric name at line 191 is interpreted as the metrics of $E$ and $F$, respectively.
