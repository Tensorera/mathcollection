# Proposition 2.5. Continuity of v

**Label:** Proposition 2.5. Continuity of v

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s02-homology-groups-of-cells-and-spheres-applications.tex#L104-L106)

Assume $f(x)\ne x$ everywhere. Put $d=x-f(x)$, $a=\|d\|^2>0$ and $b=x\cdot d$. The forward intersection of $x+td$ with the unit sphere is given by

```math
t(x)=\frac{-b+\sqrt{b^2+a(1-\|x\|^2)}}{a},\qquad v(x)=x+t(x)d.
```

This is the nonnegative root of the intersection equation. At an interior point the other root is strictly negative. At a boundary point $b=1-x\cdot f(x)>0$, since equality in Cauchy–Schwarz with $\|f(x)\|\le1$ would force $f(x)=x$. Thus the displayed root is zero there and the other is negative. All quantities are continuous, the radicand is nonnegative and the denominator never vanishes. Hence $v$ is continuous and fixes the boundary. This contradicts the no-retraction result.

**Source defect.** Line 106 cites Proposition 8.3. The no-retraction statement in this section is Proposition 2.3, applied with the dimension shifted by one.
