# §7. Footnote 1 (Lebesgue number)

**Label:** §7. Footnote 1 (Lebesgue number)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch02-s07-the-subdivision-of-singular-cubes-and-the-proof-of-theorem-6-3.tex#L100-L108)

Let $S$ be a nonempty compact metric space with open cover $\mathcal V$. For every $x$ choose $r_x>0$ such that $B(x,2r_x)$ lies in some $V_x\in\mathcal V$. Compactness supplies a finite subcover by $B(x_i,r_{x_i})$. Set $\varepsilon=\min_i r_{x_i}>0$. If a nonempty set $D$ has diameter less than $\varepsilon$, choose $y\in D$ and $i$ with $y\in B(x_i,r_{x_i})$. For any $z\in D$ the triangle inequality gives $d(z,x_i)<\varepsilon+r_{x_i}\le2r_{x_i}$, so $D\subset V_{x_i}$. The empty subset causes no difficulty for a nonempty cover. For the empty space the usual formulation concerning nonempty subsets is vacuous.

Applied to the inverse-image cover of $I^n$, this works because the cover interiors cover the target. A subcube after $q$ subdivisions has diameter $2^{-q}\sqrt n$, eventually smaller than $\varepsilon$. Thus each such cube maps into a single cover member. For dimension zero no subdivision is necessary.
