# §7.3 — The two-sided β-shift and prescribed topological entropy

**Label:** §7.3 — The two-sided β-shift and prescribed topological entropy

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L100-L106)

For every $i\in\mathbb Z$ the map taking a bilateral sequence to its right-infinite tail starting at $i$ is continuous in the product topology. The bilateral space $\widetilde X_\beta$ is the intersection of the inverse images of the closed set $X_\beta$ under these maps. Hence it is closed. Reindexing the tails proves invariance under both shifts, so the restricted bilateral shift is a homeomorphism.

Every finite word in the bilateral system occurs in some right-infinite tail, hence belongs to the unilateral language. Conversely take any word occurring in $X_\beta$ and shift a sequence containing it until that occurrence begins at the first coordinate. Extend the resulting right-infinite sequence to the left by zeros. Any tail beginning before the original first coordinate starts with zero, strictly below $a_1$, and all its later tails satisfy the prescribed inequalities. Thus the extension belongs to $\widetilde X_\beta$. The two word counts coincide for every $n$, so Theorem 7.13 gives bilateral entropy $\log\beta$ as well.

For any prescribed $h>0$ take $\beta=e^h$. If it is an integer use the full shift on $\beta$ symbols. Otherwise use the constructed $\beta$-shift. In both cases the bilateral construction provides a homeomorphism of entropy $h$.
