# Chapter II, Lemma 10.2 — Subdivision and Euler characteristic

**Label:** Lemma 10.2, subdivision check

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch02-s10-the-genus-formula-for-nonsingular-curves.tex#L67) · [Lemma 10.2](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch02-s10-the-genus-formula-for-nonsingular-curves.tex#L44)

**Status:** Solved

Inserting a vertex into an edge increases both $V$ and $E$ by one. Drawing a diagonal across a polygonal face increases both $E$ and $F$ by one. Inserting an interior vertex of a $k$-gon and joining it to all boundary vertices changes $(V,E,F)$ by $(1,k,k-1)$. Every one of these changes preserves $V-E+F$.

More generally subdivide the old edges first, and consider any subdivision of one old disk face with its boundary fixed. If it introduces $v$ interior vertices, $e$ additional edges and $f$ small disk faces, the planar Euler formula applied to its boundary polygon and interior graph gives $v-e+f=1$. Here the boundary vertices and edges cancel, and the exterior face has been removed from the sphere formula. The total change is therefore $v-e+(f-1)=0$. Summing over the original faces proves invariance under the refinements needed to put handle attachments along edges. Transporting a cell structure by a homeomorphism itself changes none of the counts.
