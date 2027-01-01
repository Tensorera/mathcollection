# §4.12 — One-sided countable Lebesgue spectrum

**Label:** §4.12 — One-sided countable Lebesgue spectrum

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s12-non-invertible-transformations.tex#L4)

Let $H=L^2(\mathcal B)$, $U=U_T$ and $W=H\ominus UH$. The isometry $U$ gives $U^nH=L^2(T^{-n}\mathcal B)$ and $U^nW=U^nH\ominus U^{n+1}H$. Telescoping and reverse martingale convergence yield $H\ominus L^2(B_\infty)=\bigoplus_{n\ge0}U^nW$.

If pullback is not onto then $W\ne0$. Each positive atom $A$ of $\mathcal B$ is periodic modulo zero under pullback, since recurrence gives a positive intersection with some $T^{-n}A$, and atomicity and equal mass force equality. Thus $T^{-1}A$ is itself an atom of $\mathcal B$ (it is a member of the periodic cycle, or use the inverse on that cycle and equal masses). More explicitly, the forward trajectory of an atom in the measure algebra enters atoms of at least its mass, and the return forces equality throughout. Equivalently $A\subset T^{-n}A$ with equality implies every subset of $T^{-1}A$ pulls back by $T^{-(n-1)}$ to a subset of $A$. Hence $W$ vanishes on every atom of $T^{-1}\mathcal B$. For $0\ne f\in W$, split $E(|f|^2\mid T^{-1}\mathcal B)dm$ on that algebra into infinitely many disjoint positive pieces. Their indicators times $f$ are orthogonal nonzero members of $W$. If $H$ is separable this gives countably infinite multiplicity.

Line 4 allows arbitrary probability spaces. An uncountable product of fair binary one-sided shifts has uncountably many orthogonal centered first-coordinate functions in $W$. Also for invertible maps $W=0$. Thus the literal countably infinite basis needs both separability and a nonzero defect. On the standard-space invertible factor the remaining spectral reduction follows from Theorem 4.36.
