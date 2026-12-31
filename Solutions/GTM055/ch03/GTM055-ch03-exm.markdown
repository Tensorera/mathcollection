# Chapter 3 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L103-L115) · [Variation](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L59-L65) · [Jordan decomposition](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L101-L107)

**Status:** Solved

For increasing $f$ the limits are $f(c-)=\sup_{a\le t<c}f(t)$ and $f(c+)=\inf_{c<t\le b}f(t)$ wherever defined. The endpoint values bound both sets. Approximating the supremum from below and using monotonicity forces every sufficiently late left-hand value within the prescribed tolerance, and the infimum argument works on the right. For decreasing $f$ apply this to $-f$. In the increasing case $f(c-)\le f(c)\le f(c+)$, so matching limits imply continuity.

For a finite selection $t_1<\cdots<t_k$, write $l_i=f(t_i-)$ and $r_i=f(t_i+)$, using $l_i=f(a)$ at $a$ and $r_i=f(b)$ at $b$. For increasing $f$,

```math
f(a)\le l_1\le r_1\le l_2\le r_2\le\cdots\le l_k\le r_k\le f(b).
```

Consequently $\sum_i\delta_{t_i}\le f(b)-f(a)$. Taking the supremum of finite sums and applying the same result to $-f$ proves the monotone assertion.

For real bounded-variation functions the Jordan decomposition gives a difference of two increasing functions, hence one-sided limits. For complex $f$, both real and imaginary parts have bounded variation because their increments are bounded in modulus by those of $f$, so the same conclusion follows. For any finite selection of points choose disjoint ordered intervals $[u_i,v_i]$ surrounding them, taking $u_i=a$ at the left endpoint and $v_i=b$ at the right endpoint. A partition containing their endpoints gives $\sum_i|f(v_i)-f(u_i)|\le V(f;a,b)$. Let $u_i$ approach $t_i$ from the left and $v_i$ from the right wherever applicable. The finite sum tends to $\sum_i\delta_{t_i}$. Taking the supremum proves the variation bound.

Line 115 needs qualification if a jump means unequal one-sided limits. A bounded-variation function may have a removable discontinuity. For $a<c<b$ take $f=\chi_{\{c\}}$. It has variation $2$, equal one-sided limits zero at $c$, and $f(c)=1$. Thus all defined one-sided limits exist, but discontinuities can include removable ones as well as jumps. The stated inequality remains valid.
