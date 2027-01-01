# 0.2.2 Orientation

**Label:** 0.2.2 — The reader is invited to triangulate this surface

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch00-s02-ss02-orientation.tex#L6-L32)

Take $[0,3]\times[0,1]$ with $(0,y)\sim(3,1-y)$. Write $a_i=(i,0)$ and $b_i=(i,1)$, so $a_3=b_0$ and $b_3=a_0$. In strip $i=0,1,2$ use triangles $[a_i,a_{i+1},b_{i+1}]$ and $[a_i,b_{i+1},b_i]$. After identification all triangles have distinct vertices, different strips meet only along their common vertical edge or its faces, and the three pairs of adjacent columns are distinct. This is a triangulation.

A coherent orientation would lift to the rectangle. Across every diagonal and interior vertical edge the two triangles must have the same planar sense of rotation to induce opposite edge directions. The adjacency graph is connected, so all triangles have the same sense. The two extreme vertical sides then have opposite planar boundary directions. Reversing the height in the gluing makes those directions agree on the seam, contradicting coherence.

**Source convention.** The ordered vertices of an $n$-simplex end at $P_n$, and the induced orientation on the face omitting $P_i$ uses the sign $(-1)^i$. Lines 6–8 omit this sign and list one extra vertex. Without the sign the face orientation depends on the chosen representative.
