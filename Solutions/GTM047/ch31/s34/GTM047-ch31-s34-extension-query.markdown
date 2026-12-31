# Section 34 — extension query

**Label:** Section 34 — extension query

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch31-s34-plh-approximations-of-homeomorphisms-for-polyhedral-3-cells.tex#L307)

**Status:** Solved

The intended restriction is $f|_N=f_1$. In general the answer is no. Choose $K$ to be a triangulated 3-ball and $h$ the identity, with $N$ a very thin regular neighborhood of its 1-skeleton. Take an edge $e$ of a triangular face $\sigma$ and a small meridian disk across the interior of its edge tube. Let $J=\partial\sigma$. A disk twist supported in a short product portion of this tube fixes the central core pointwise and changes a parallel copy of the core by one meridional turn. In PL coordinates construct it by cutting the tube across the disk and performing one full twist of the lateral annulus, fixing the end disks, then extending across the prism while keeping the central interval fixed by radial coning on a suitable subdivision.

Let $f_1$ be this self-homeomorphism of $N$. It leaves $N$ and the graph invariant, and can be supported away from every splitting disk by choosing the short portion between one split and the adjacent vertex. In particular the dual cells and splitting disks are unchanged as sets. The incidence and neighborhood requirements of Lemma 1 are the same as for the identity. By making the support sufficiently small its displacement is less than $\varepsilon/3$.

For the obstruction choose a small parallel polygon $J'$ of $J$ inside the face $\sigma$, contained in $N$ and disjoint from $J$. Its circuit bounds the inner polygonal disk in $K-J$, so its linking number with $J$ is zero. It passes once along the chosen edge tube. After the disk twist, $f_1(J')$ acquires one meridional circuit about $J$, changing that linking number by $\pm1$. This follows by cutting at the transverse meridian disk, where the two parallel strands differ by exactly one full turn. Since $f_1(J)=J$, an embedding of the original ball agreeing with $f_1$ on the part of $N$ in $K$ would map the inner spanning disk to a disk disjoint from $J$ bounded by $f_1(J')$. Nonzero linking makes this impossible.

There is also a domain issue in the printed query: the regular neighborhood in the proof is taken in an ambient open set and may extend beyond $K$. The counterexample already forbids agreement on $N\cap K$, so it applies to the meaningful restriction and also to any proposed extension over an ambient neighborhood.
