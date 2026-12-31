# GTM154 · Chapter 9 · Y.

- **Statement:** [ch09-ex01-problems.tex · Y.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch09-ex01-problems.tex)
- **Status:** Solved

(i) Nonempty clopen subspaces inherit the three properties by X and completeness by closedness. In a nonempty countable product the finite-coordinate cylinders from countable clopen bases give a countable clopen base, and the product is Hausdorff. A nonempty compact open would project onto a nonempty compact open subset of a factor, since projections are continuous and open. With complete factor metrics use 6H's weighted metric, which induces the product topology by its finite-head and small-tail estimates. Each projection is uniformly continuous, so 8N gives completeness (use maximum for finite products).

For both real subspaces the usual rational interval base restricts to a countable base. Intervals with endpoints outside the subspace give a clopen base by density of its complement. Every nonempty relative open contains a sequence tending to an omitted real point inside an ambient interval, so cannot be compact. The irrationals are a countable intersection of open complements of rational singletons, hence completely metrizable by 8D. The rationals are a countable union of nowhere dense singletons without isolated points, contradicting Baire for any compatible complete metric.

(ii) Finite prefix cylinders form a countable clopen base and the Baire metric is compatible by 6G and complete by 8V. Each nonempty open set contains a cylinder projecting onto all positive integers in an unrestricted coordinate. Its projection is therefore infinite discrete, impossible for a compact set.

(iii) Fix a compatible complete metric on $X$. Recursively partition each current nonempty clopen piece into countably infinitely many nonempty clopen children of diameter below $2^{-n}$ at depth $n$ by X, using the restricted metric. Label children by positive integers. Every branch determines exactly one point by completeness and shrinking closed sets, and every point follows one branch. The resulting map from the sequence space is continuous by the diameter bounds and has continuous inverse since cylinders correspond to open pieces. Thus any two S-spaces are homeomorphic.

For complete separable nonempty $Y$ start with $Y$ and cover each current closed set at depth $n-1$ by countably many nonempty closed children of diameter below $2^{-n}$. Intersect with closed balls of radius $2^{-n-2}$ about a countable dense set, discard empty intersections and repeat entries if necessary. Each branch again defines a single point continuously by shrinking diameters. Each point follows at least one branch by coverage. Compose this surjection with the homeomorphism from $X$ to the sequence space.
