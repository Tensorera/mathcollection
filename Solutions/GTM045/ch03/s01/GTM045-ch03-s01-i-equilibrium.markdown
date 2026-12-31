# I. Physical statistics. — Statistical equilibrium.

**Label:** I. Physical statistics. — Statistical equilibrium.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-complements-and-details.tex#L41)

**Status:** Solved

Work in the continuous leading Stirling approximation at an interior feasible point. For each level replace the sum of $\log(g-jc)$ by $\int_0^n\log(g-ct)\,dt$ and $\log(n!)$ by $n\log n-n$. For $c=0,\pm1$ this is also the leading term obtained directly from the factorials, ignoring unit shifts. The resulting contribution $F$ has $F'(n)=\log((g-cn)/n)$ and $F''(n)=-g/[n(g-cn)]<0$ on $n>0$, $g-cn>0$.

At an interior maximum the gradient annihilates all variations with $\sum\delta n_k=\sum e_k\delta n_k=0$. Hence it belongs to the span of the two constraint normals. Writing $F_k'(n_k)=\lambda+\mu e_k$ gives $n_k=g_k/(e^{\lambda+\mu e_k}+c)$. Substitution into the two constraints gives precisely the two sums in line 65. Strict concavity makes any such feasible point the unique maximizer in this approximation. The same argument applies to convergent infinite sums when the supporting tangent inequalities can be summed. For $c=0,-1,1$ the denominators are respectively $e^{\lambda+\mu e_k}$, $e^{\lambda+\mu e_k}-1$ and $e^{\lambda+\mu e_k}+1$.

Line 45 uses plus signs for the multipliers, so its multipliers must be negated to obtain line 59. For photons drop the particle-number constraint and set $\lambda=0$, retaining the energy constraint. Line 52's instruction to suppress the second relation is misleading if it means the second equation on line 49. Boundary optima require one-sided conditions, and the continuous calculation need not give exact integer occupations.
