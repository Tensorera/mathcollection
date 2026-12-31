# Chapter 5 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L304-L308) · [One-point compactification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L216-L222)

**Status:** Solved

**(i)** Let $E=\widehat{\mathbb C}\setminus\Delta$. For a closed rectifiable arc in $\Delta$, its winding number is locally constant off its range and vanishes in the unbounded complementary component. Extending it by zero at infinity therefore gives a continuous integer-valued function on $E$. If $E$ is connected, this function is constant and equals its value zero at infinity. Thus every such arc is null in the winding-number sense.

Conversely, if $E$ is disconnected, write it as a disjoint union of two nonempty relatively clopen sets $K,H$ with $\infty\in H$. Both are compact in the sphere, and $K$ is a compact subset of the plane. The open planar set $U=\widehat{\mathbb C}\setminus H$ contains $K$, and $U\setminus K=\Delta$. By [Problem K](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L182-L196) there is a formal sum of closed rectifiable arcs in $\Delta$ with winding number one at each point of $K$. At a fixed point of $K$ at least one summand has nonzero winding. This contradicts simple connectivity and proves the equivalence.

**(ii)** Fix $z_0\in\Delta$. Every point of the open connected set $\Delta$ is accessible from $z_0$ by a polygonal path, since the accessible set and its relative complement are open by joining nearby points with line segments. Define $F(z)$ as the integral of $f$ along any such path to $z$. Two choices followed in opposite directions form a closed rectifiable arc, whose integral vanishes by simple connectivity and [Problem O(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L291-L297). Thus $F$ is well defined. For small $h$ the connecting segment lies in $\Delta$, giving

```math
\frac{F(z+h)-F(z)}h=\int_0^1 f(z+th)\,dt\longrightarrow f(z).
```

Continuity of $f$ proves the limit, so $F$ is the required primitive.
