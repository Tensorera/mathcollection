# Lemma 26.15. — What first-order order theory detects about ordinals

**Label:** Lemma 26.15.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L239)

**Status:** Solved

For each $m>0$ the positive multiples of $\omega^m$ among the points of an ordinal are definable. For $m=1$ use nonzero points without an immediate predecessor. For the next level use points below which the preceding positive multiples are nonempty and strictly cofinal. Ordinal division shows that this picks exactly the positive multiples of $\omega^{m+1}$, since a remainder or a successor quotient leaves a last preceding block boundary. Include the minimum to define all boundaries $D_m$.

For every fixed $\xi<\omega^\omega$ there is a sentence $E_\xi$ saying that an order, known to be an ordinal, has type $\xi$. For finite $\xi$ count points. Inductively write $\xi=\omega^m k+\rho$ with $k>0$, $\rho<\omega^m$. If $\rho>0$, require exactly $k+1$ boundaries $D_m$, and require the final segment starting at the last boundary to satisfy $E_\rho$ by relativization. If $\rho=0$, require exactly $k$ boundaries and a final block of length exactly $\omega^m$. To express this last property, adjoin a formal top point and test that its distance from the last boundary is a positive multiple of $\omega^m$. This is first-order expressible in the original order by splitting each quantified variable into the old-domain case and the formal-top case, evaluating comparisons to the top directly. As no intermediate boundary remains, the distance is exactly one block. The same formal-top device permits the empty order test in relativized intervals.

Now write $\alpha=\omega^\omega q+\delta$ and $\beta=\omega^\omega q'+\zeta$. Choose $m$ with $\delta,\zeta<\omega^m$. The remainder modulo $\omega^m$ is zero precisely when the formal top is a boundary. For a nonzero remainder $\rho$ it is detected by a last boundary whose inclusive final segment has type $\rho$, using $E_\rho$. Thus elementary equivalence forces $\delta=\zeta$. If either ordinal is below $\omega^\omega$, its sentence $E_\xi$ forces equality outright.

This treatment includes zero remainders, where the source's proposed witness at the endpoint need not be in the domain. A minimum is expressed by $\neg\exists y(y<x)$, not by excluding $y\le x$.
