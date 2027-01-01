# 16.4.7(1)(b)

**Label:** 16.4.7(1)(b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L300)

Put $r=2-\varepsilon$ and $h=2^{-m}$. Given an increasing partition of integers, replace each selected approximant value by the value of the interpolant at its corresponding stopping point. These points occur in nondecreasing spatial order. Repeated points may be dropped. An exterior value zero may be treated by adjoining a point at the corresponding infinity and using $\phi(x)\to0$ there.

All selected values are multiples of $h$, so every nonzero increment $d$ has $|d|\geq h$ and $|d|^r\leq h^{r-\beta}|d|^\beta$. The $\beta$-power sum over the selected stopping points is at most the integer $\beta$-variation of the original sequence, because linear interpolation preserves that variation. Thus

$$V_r(\phi_m)^r\leq h^{r-\beta}V_\beta(\phi)^\beta=2^{(\beta-2+\varepsilon)m}V_\beta(\phi)^\beta.$$

The selected subsequence is important. If the sum at line 311 is read as the sum over every adjacent stopping point, the asserted majorization can fail for $r>1$, since two consecutive increments of the same sign can have a larger combined $r$th power. The argument above proves (16.4.15) without that reading.
