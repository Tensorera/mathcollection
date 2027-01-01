# Corollary 9.15.1

**Label:** Corollary 9.15.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L82-L88)

The strict neighborhood test in Theorem 8.2 gives the missing finiteness. Indeed, take $\varepsilon=1$ and $m=\mu$ in $h_m(T)<h_\mu(T)+\varepsilon$. This excludes $h_\mu(T)=+\infty$ even though Definition 8.1 permits that value in general. The resulting neighborhoods cover the compact space $M(X,T)$, so a finite subcover gives a uniform finite bound. By the variational principle $h(T)=\sup_\mu h_\mu(T)<\infty$.

The space $C(X,\mathbb R)$ is separable because $X$ is compact metrizable. The pressure functional is finite, continuous and convex by Theorem 9.7. Mazur's differentiability theorem gives a dense set of points of Gâteaux differentiability of a continuous convex function on a separable Banach space. At such a point $f$, applying the tangent inequality to $tu$ with both signs of $t$ shows that every tangent functional agrees with the derivative on every $u$. Tangents exist by Hahn–Banach, so $t_f$ is a singleton. Theorem 9.15 and the assumed upper semicontinuity give $M_f=t_f$ at those points. In particular the argument applies to the finite-alphabet full shift.

The source omits finite entropy from the statement although its proof invokes Theorem 9.15, which assumes it. Under the alternative extended-real limsup definition of upper semicontinuity this matters. Take a strictly ergodic compact metric model of the two-sided Lebesgue Bernoulli shift (mixing on a standard nonatomic probability space, with entropy at least $\log k$ from the independent equal-interval coordinate partition for each $k\ge2$), supplied by the Jewett–Krieger theorem, and take two disjoint copies. Every invariant probability is a convex combination of their two unique invariant probabilities, hence has entropy $+\infty$. The entropy map is identically infinite and upper semicontinuous in the extended sense. By the pressure variational principle and Definition 9.8, every continuous potential is bounded and has infinite pressure, hence has both component measures as equilibrium states. Thus the unrestricted formulation fails under that convention.
