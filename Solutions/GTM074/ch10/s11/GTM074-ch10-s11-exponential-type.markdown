# 11 INTEGRAL FUNCTIONS OF ORDER 1

**Label:** §11 — Exponential type under convergence of reciprocal moduli

**Status:** Solved

[Source, lines 201–214](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch10-s11-integral-functions-of-order-1.tex#L201-L214)

By the triangle inequality, $|(1-w)e^w|\le(1+|w|)e^{|w|}\le e^{2|w|}$. Apply this estimate to the finite partial products in (6) and pass to the limit. With $S=\sum_n|z_n|^{-1}<\infty$ this gives

$$|f(z)|\le e^{\Re A+(|B|+2S)|z|}.$$

For $|z|\ge1$ any $C>|B|+2S+\max(0,\Re A)$ yields (7). Equivalently there is a global bound $|f(z)|\le K e^{C|z|}$.

**Source qualification.** If (7) is intended literally for every $z$, its strict inequality at zero requires $|f(0)|<1$, which does not follow from convergence. For example $2e^z$ has no zeros and violates it at zero. The large-radius estimate above proves the growth assertion without extra normalization.
