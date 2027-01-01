# Chapter V, §8 — The two-variable valuation

**Label:** Chapter V, §8, verification of the two-variable valuation

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex05-exercises.tex#L112)

**Status:** Solved

The claimed presentation with both polynomial constant terms nonzero fails for $\xi+\eta$. Its separate orders along $\xi=0$ and $\eta=0$ are zero, forcing $m=n=0$ in such a presentation, but then $(\xi+\eta)q=p$ has zero constant term. The zero value in the additive convention should be $\infty$.

For a nonzero polynomial $f$ define $v(f)$ as the lexicographically least exponent pair in its support. The product of the two least monomials is the unique contribution of least exponent in a product, by translation invariance, and its coefficient is nonzero. Hence $v(fg)=v(f)+v(g)$. Cancellation can only raise the minimum in a sum, so $v(f+g)\ge\min(v(f),v(g))$ with $v(0)=\infty$. Define $v(f/g)=v(f)-v(g)$ for nonzero fractions. Cross multiplication proves independence, and taking a common denominator proves the same sum inequality for fractions. This agrees with $(m,n)$ wherever the source's presentation exists, since both polynomial factors there have least exponent $(0,0)$.
