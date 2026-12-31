# GTM154 · Chapter 8 · T.

- **Statement:** [ch08-ex01-problems.tex · T.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch08-ex01-problems.tex)
- **Status:** Solved

Cantor cylinders are nonempty compact clopen sets of diameter $3^{-n}$ at level $n$. Thus continuous images are nonempty compact and closed, nested by inclusion, with diameters tending uniformly to zero by uniform continuity on compact $C$.

(i) The printed equality assertion is false. Take $k_n=n$, $X=\{0,1\}$ discrete, assign both points to each first-level cylinder and only zero at every later level. All three hypotheses hold, but the deeper images force a constant zero map.

What they ensure is a unique map sending each cylinder **into** its assigned set. Along a branch the closed nonempty sets are nested with shrinking diameters, so completeness gives a unique common point (select one point per stage for a Cauchy sequence). This determines the map, continuous because shared sufficiently deep clopen cylinders force arbitrarily close outputs. Under (e') equality follows since any assigned point can be followed through successive children containing it, determining a Cantor input by nested compact cylinders of shrinking diameter.

(ii) Start with $X$ assigned to the root. At stage $n$ cover each of the finitely many current compact sets by finitely many nonempty compact subsets of diameter at most $2^{-n}$, intersecting with closed balls from a finite $2^{-n-1}$ net. Choose a common positive level increment $r$ with $2^r$ at least every cover size. Assign these sets to descendants at that depth, repeating as necessary. This gives (e') including coverage from the root. Compactness implies completeness so (i) gives a continuous surjection.

(iii) Work in closed complete $P$. Start with relative open set $P$. In each current nonempty open set choose two distinct points by perfection. Choose small relative open balls about them with disjoint closures inside the parent and diameters of closures at most $2^{-n}$ at depth $n$, possible by openness and positive separation. Assign the closures to the two child cylinders and continue inside the open balls. The inclusion construction of (i) gives a continuous injection since distinct branches separate. Compact domain and Hausdorff target give a homeomorphism onto its image.
