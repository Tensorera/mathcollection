# Chapter 5 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L329-L335)

**Status:** Solved

**(i)** After a rigid motion suppose the centers lie on the real axis. Inductively assume the functions through index $k-1$ have glued to an analytic function on $G=\bigcup_{j<k}D_j$. The set $G\cap\mathbb R$ is an interval because successive real diameter intervals overlap. Indeed two overlapping disks with real centers have overlapping real diameters. Every vertical fiber of $G$ is an interval centered on the real axis, being a union of such intervals. The same is true for $G\cap D_k$, whose real trace is the intersection of two intervals and is nonempty since $D_{k-1}$ meets $D_k$.

Consequently $G\cap D_k$ is path connected. Each point joins its real projection by a vertical segment in that intersection, and the projections join along its real trace. The old analytic function and $f_k$ agree on the nonempty open overlap $D_{k-1}\cap D_k$, so the identity theorem gives agreement on all of $G\cap D_k$. They glue, completing the induction without any ordering requirement on the centers. Uniqueness follows from the prescribed restrictions.

**(ii)** The compact polygonal range lies in the open domain, so choose $r_*>0$ such that every open disk of radius $r_*$ centered on the path lies in $\Delta$. For example use half its positive distance to the complement when the complement is nonempty. Subdivide each edge into finitely many segments shorter than $r_*$. Use disks of radius $r_*$ centered at successive subdivision points, including the vertices. Consecutive disks overlap, and their functions are restrictions of $f$, so they agree on the overlaps. Begin with the prescribed disk and, if necessary, insert the chosen smaller disk with the same center, on which the restrictions agree. At each common vertex use the same function element for both neighboring edge chains. Chaining gives the requested analytic continuation along the entire polygon.
