# Proposition 1.2.1, parallel translation proof

**Label:** Proposition 1.2.1, parallel translation proof

[Deferred details](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch01-s02-time-orientability.tex#L20) · [Statement](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch01-s02-time-orientability.tex#L8) · [Cone components](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch01-s01-causal-character.tex#L126)

**Status:** Solved

The timelike set is open by continuity of $(y,v)\mapsto g_y(v,v)$. Line 20 cites Exercise 1.1.9(b) for timelike components. The intended part is (a), since (b) concerns the lightcone.

Fix $x$ and its two timelike cones $C^+,C^-$. For each sign let $A^\pm$ consist of all endpoints of parallel translates of vectors in $C^\pm$ along paths starting at $x$. Metric compatibility makes transport a linear isometry, invertible by reversal, so it maps each cone onto a whole cone. Every point can be reached by a piecewise smooth path since $M$ is connected. Hence the two sets cover the timelike bundle.

Every endpoint is joined within its set to the starting vector by the parallel lift itself, using initial path segments. Each starting cone is path connected, so both sets are path connected. Each is also open. Around a reached point $y$, append radial paths in a normal neighborhood of $y$. Smooth dependence of parallel transport gives a bundle trivialization carrying the reached cone at $y$ onto an open family of cones inside the same set.

If the sets intersect, their union is connected. Otherwise they separate the bundle into exactly two connected components. This proves the proposition by parallel translation.
