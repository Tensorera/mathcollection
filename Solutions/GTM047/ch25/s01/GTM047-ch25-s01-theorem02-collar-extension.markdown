# Theorem 26.2 — collar extension verification

**Label:** Theorem 26.2 — collar extension verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch25-s01-bicollar-neighborhoods-an-extension-of-the-loop-theorem-26.tex#L40)

**Status:** Solved

The displayed attachment formula contains an error. The attaching disk must be $d'_{i+1}=d_{i+1}\cup\rho_i(e_{i+1}\times[0,1])$, with $e_{i+1}=d_{i+1}\cap\bigcup_{j\le i}d_j$. The printed intersection with the strip over $e_i$ cannot describe the requisite disk. In the domain the corresponding set is

$$F=(d_{i+1}\times\{0\})\cup(e_{i+1}\times[0,1]).$$

For a collection of disjoint attaching arcs this is a disk obtained from the bottom disk by adding rectangular tabs. When all the boundary is shared, the same construction adds a full collar and still gives a disk. The existing prescription on $F$ is the identity on the bottom and $\rho_i$ on the strips, agreeing on their seams. It maps $F$ PL homeomorphically onto the corrected attaching disk on the boundary of the remaining region.

Choose the new ball $C_{i+1}$ there, meeting that boundary in precisely $d'_{i+1}$, as in Problem 26.2. The complementary closed disks in the two ball boundaries can be matched by extending the already specified rim homeomorphism by coning. The resulting PL boundary-sphere homeomorphism extends over the balls by coning in PL ball coordinates. It agrees with $\rho_i$ on all common strips, so pasting gives the extension on $(\bigcup_{j\le i+1}d_j)\times[0,1]$. Here the index in the union must be $j$, correcting the repeated $d_i$ in the source.
