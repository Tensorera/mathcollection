# Chapter 11 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L314-L368)

**Status:** Solved

(i) The one-edge path gives $0\le\rho_0(x,y)\le w(y-x)$ and the diagonal value zero. Reversal preserves cost by symmetry, translation preserves every increment, and concatenation of paths within arbitrarily small errors of their infima gives the triangle inequality. Thus $\rho_0$ is an invariant pseudometric and $\delta(x)=\rho_0(x,0)\le w(x)$. Multiplying a path by a scalar of modulus at most one does not increase its cost under (a). Taking infima gives contraction. Condition (b) passes to $\delta$ by domination. Together with the pseudometric properties this gives a deminorm.

Assume (15). For a path of cost $S$ prove $w(z_n-z_0)\le2S$ by induction on the number of edges, allowing the empty path with zero cost. The one-edge case is immediate. Choose an edge $j$ with the costs strictly before and strictly after it both at most $S/2$, by crossing the halfway point in the cumulative costs, or choosing any edge if $S=0$. The induction hypothesis bounds the endpoint weights of the two outer subpaths by $S$ each. The middle edge has weight at most $S$. Applying (15) to these three pieces yields the claim. Taking the infimum gives $w/2\le\delta$.

(ii) Zero belongs to every $V_n$, so $w(0)=0$. For fixed $x$ and $a_k\to0$, eventually $a_kx\in V_n$ for each fixed $n$ by scalar continuity. Thus $w(a_kx)\to0$. Balancedness gives (a) and symmetry. By nesting, $w(z)\le2^{-n}$ exactly when $z\in V_n$, since the possible positive values are dyadic and a positive infimum is attained. If the maximum in (15) is $2^{-m}$ with $m\ge1$, the three increments belong to $V_m$ and their sum belongs to $V_{m-1}$, with $V_0=E$ handling $m=1$. Hence the endpoint weight is at most $2^{1-m}$. For maximum one the bound is automatic. For maximum zero all three increments are in every $V_m$, and their sum is too. This proves (15).

(iii) For arbitrary prescribed neighborhoods $V_n$, choose balanced open zero neighborhoods $U_n\subset V_n$ recursively, starting with $U_0=E$, so $U_n+U_n+U_n\subset U_{n-1}$. This follows from continuity of triple addition and Problem M by shrinking inside $V_n$. The sequence is nested since zero belongs to each member. Apply (ii) and (i) to it. The resulting deminorm satisfies $w/2\le\delta\le w$. On $U_n$ it is at most $2^{-n}$, so it is continuous at zero in the original topology and everywhere by the reverse triangle inequality. Conversely $\{x:\delta(x)<2^{-n-1}\}\subset U_n\subset V_n$. Thus every prescribed neighborhood remains a neighborhood for the induced topology. Apply this construction to a constant sequence for each original zero neighborhood. Every resulting deminorm is continuous in the original topology, and their joint topology has a neighborhood inside every original zero neighborhood. By translation the two topologies coincide.
