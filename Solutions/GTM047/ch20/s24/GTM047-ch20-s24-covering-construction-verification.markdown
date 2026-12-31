# Section 24 — covering-space construction verification

**Label:** Section 24 — covering-space construction verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch20-s24-covering-spaces.tex#L74)

**Status:** Solved

Write $H$ for the chosen subgroup of $\pi_1(M,P_0)$. The relation on paths is an equivalence relation by the subgroup axioms and cancellation of a path followed by its reverse. For a simply connected path-connected open set $U$ about the endpoint of $p$, write $V(p,U)$ for the classes of paths $pq$ with $q$ in $U$ starting at that endpoint.

For a specified endpoint $Q\in U$ all such $q$ give the same class, since any two are homotopic relative to their endpoints in $U$. Changing $p$ within its class also makes no difference, by cancellation. Hence the endpoint map gives a bijection $V(p,U)\to U$. Two such sets over the same $U$ that meet coincide: from a common representative one can continue within $U$ to any other endpoint, using inverse paths to return to either starting point. At a point of intersection of sets over different open sets, choose a smaller simply connected open set within their intersection. Continuing the common class there gives a basic neighborhood contained in both. This proves the basis property and also shows that each of the displayed bijections is a homeomorphism.

Every point of $M$ is reachable by a path from $P_0$. The inverse image of $U$ is therefore the disjoint union of the sheets just constructed, one for each point over a fixed member of $U$. The fibers are discrete with no accumulation points. They are at most countable because a connected locally finite polyhedron has countable fundamental group, by the edge-path description, and the fiber over $P_0$ consists of the right cosets of $H$. The paths $t\mapsto[p|_{[0,t]}]$, with the usual reparametrization, are continuous in the displayed charts and join the constant class to every class. Thus the total space is path connected.

A loop based at $P_0$ lifts from the constant class to a closed loop exactly when its class belongs to $H$. In particular the trivial subgroup gives a simply connected covering by injectivity of the induced homomorphism, and the full group gives one sheet and hence a homeomorphism.
