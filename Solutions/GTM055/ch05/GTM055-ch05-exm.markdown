# Chapter 5 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L244-L250)

**Status:** Solved

Off the diagonal the displayed quotient is continuous by the usual rules. At $(a,a)$ choose an open disk centered at $a$ with closure contained in $U$. For $\zeta,\lambda$ in this disk, integration along the straight segment and the fundamental theorem of calculus give

```math
g(\zeta,\lambda)=\int_0^1 f'(\lambda+t(\zeta-\lambda))\,dt.
```

For distinct arguments this follows by dividing the increment formula for $f$ by $\zeta-\lambda$. For equal arguments it gives $f'(\lambda)$ directly. Convexity keeps the whole segment inside the disk, and every point of the segment has distance at most $\max(|\zeta-a|,|\lambda-a|)$ from $a$. Thus the difference from $f'(a)$ is bounded by the supremum of $|f'(z)-f'(a)|$ over that shrinking closed disk. Since a locally analytic function has continuous derivative, this bound tends to zero. This proves continuity at every diagonal point as well.
