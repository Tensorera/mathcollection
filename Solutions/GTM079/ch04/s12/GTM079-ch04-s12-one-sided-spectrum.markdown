# §4.12 — One-sided countable Lebesgue spectrum

**Label:** §4.12 — One-sided countable Lebesgue spectrum

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s12-non-invertible-transformations.tex#L4)

Let $H=L^2(\mathcal B)$, $U=U_T$ and $W=H\ominus UH$. The isometry $U$ gives $U^nH=L^2(T^{-n}\mathcal B)$ and $U^nW=U^nH\ominus U^{n+1}H$. Telescoping and reverse martingale convergence yield $H\ominus L^2(B_\infty)=\bigoplus_{n\ge0}U^nW$.

If pullback is not onto then $W\ne0$. Each positive atom $A$ of $\mathcal B$ is periodic modulo zero under pullback, since recurrence gives a positive intersection with some $T^{-n}A$, and atomicity and equal mass force equality. Thus $T^{-1}A$ is itself an atom because every subset of $T^{-1}A$ pulls back by $T^{-(n-1)}$ to a subset of $A$. Hence $W$ vanishes on every atom of $T^{-1}\mathcal B$. For $0\ne f\in W$, split $E(|f|^2\mid T^{-1}\mathcal B)dm$ on that algebra into infinitely many disjoint positive pieces. Their indicators times $f$ are orthogonal nonzero members of $W$. If $H$ is separable this gives countably infinite multiplicity.

Line 4 allows arbitrary probability spaces. An uncountable product of fair binary one-sided shifts has uncountably many orthogonal centered first-coordinate functions in $W$. Also for invertible maps $W=0$. Thus the literal countably infinite basis requires precisely that $W$ be separable and nonzero (the initial basis vectors must span $W$ by orthogonality to all later levels). On the standard-space invertible factor the remaining spectral reduction follows from Theorem 4.36.

To detail the reduction, read the varying tail subscripts as $\infty$ and work modulo null sets. The intersection of the decreasing measure algebras is represented by the actual tail, since the limsup of representatives from successive levels belongs to every level and represents the same class. Pullback is injective there (indeed on the entire measure algebra), hence commutes with intersections of subalgebras in this sense. Dropping level zero changes nothing. Thus pullback maps the tail onto itself, and every subalgebra mapped onto itself lies in every level by iteration. This gives a unitary restriction. On a Lebesgue space the tail has a Lebesgue factor model with invertible transformation modulo zero. If its entropy is positive, Theorem 4.36 supplies the bilateral shift part off its Pinsker algebra, leaving the zero-entropy restriction. If its entropy is zero the entire factor already qualifies.

For the multiplicity argument, pullback identifies the original atoms bijectively with those of the first pullback algebra. On each such atom $f$ is constant and has integral zero. The positive-density support of the weighted measure above therefore contains no atoms of that algebra, and there the two measures are equivalent. Repeated splitting gives the asserted pieces. Every bounded first-level measurable multiplier preserves $W$ by conditional expectation. Taking any orthonormal basis of $W$ and shifting it now gives the full basis, with its cardinality determined by $W$.
