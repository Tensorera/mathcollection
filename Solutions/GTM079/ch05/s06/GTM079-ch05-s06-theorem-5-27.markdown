# Theorem 5.27

**Label:** Theorem 5.27

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L242-L252)

The adjective ‘expensive’ in line 246 is a transcription error for ‘expansive’. By Corollary 5.22.1 we may square the homeomorphism to make it orientation preserving.

Case 1. If there is a periodic point, take a positive power $F$ having a fixed point. Infinitely many fixed points preclude expansiveness by Theorem 5.26. Otherwise choose a component of the complement of the finite fixed set. It is an open arc invariant under $F$, represented by an interval with fixed endpoints, possibly representing the same circle point. In the interval order either $F(t)>t$ throughout or $F(t)<t$ throughout. Replacing $F$ by its inverse if necessary gives the first alternative. Forward and backward iterates of any interior point converge monotonically to the respective endpoints, since an interior limit would be fixed.

Fix $z$ in the arc. The consecutive intervals $[F^nz,F^{n+1}z]$ have disjoint interiors, so their lengths tend to zero as $|n|\to\infty$. Given $\epsilon>0$, choose $N$ so their lengths are below $\epsilon$ outside $[-N,N]$. Choose $z'\ne z$ between $z$ and $Fz$ sufficiently close to $z$ that $d(F^nz,F^nz')<\epsilon$ for the finitely many remaining times. For all other times the containing interval supplies the same bound. No positive expansive constant exists.

Case 2. In the absence of periodic points use the circle semiconjugacy theorem cited as Theorem 6.18, giving a monotone continuous surjection onto an irrational rotation, with fibers points or closed arcs. If every fiber is a point the map is conjugate to an isometry of the circle. Otherwise choose a nondegenerate fiber $I$. Its integer translates are fibers above distinct rotation points and are pairwise disjoint. Their lengths tend to zero in both time directions by summability. For any $\epsilon>0$, only finitely many such intervals can have length at least $\epsilon$. Choose two distinct points of $I$ sufficiently close that their images under these finitely many iterates are within $\epsilon$ by continuity. The lengths control all remaining times. This again contradicts expansiveness. The interval iterated in line 252 is the fiber $\phi^{-1}(w_0)$.
