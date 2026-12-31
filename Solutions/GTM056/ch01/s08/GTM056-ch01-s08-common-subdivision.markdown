# §8, Finite-intersection subdivision argument

**Label:** §8, Finite-intersection subdivision argument

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch02-s09-examples.tex#L40) · [Prompt](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch02-s09-examples.tex#L58)

**Status:** Solved

Mark the vertices of both triangulations, all isolated intersection points, and the endpoints of all common intervals. Subdivide the first skeleton at the marked points on it by moves (a). The intersection hypothesis and finiteness give only finitely many marks. After splitting the second skeleton at the same marks, every open segment either coincides with a segment already present or lies inside one first triangle. Retain coincident segments just once.

In each first triangle the remaining finite embedded graph, together with the boundary, is connected. Indeed, the second skeleton is connected on a connected triangulated surface, and any path in it from an interior component to the exterior must meet the boundary. If the entire second skeleton lay in the open triangle, the complement of that triangle would lie in a single second face. In this exceptional case add an auxiliary simple connecting arc to the first boundary, meeting the graph only at its endpoint, and include it in the common refinement. More generally such arcs can connect any isolated components one at a time in complementary regions.

Grow a forest rooted at the existing boundary, adding each new vertex by a single incident segment using (c). The regions remain slit discs. Add the leftover segments one at a time. Each is an embedded arc in a region with endpoints on the boundary of its cut-open disc, so cutting along it gives two discs by the Jordan curve theorem in a disc, a move (b). If necessary subdivide an edge first to distinguish endpoint occurrences. This constructs a finite disc subdivision containing both skeletons. From the second triangulation the same construction inserts the first skeleton and any auxiliary arcs, yielding that very subdivision. Reversing this second sequence completes the passage. The changes in $(v,e,f)$ for (a), (b), (c) are $(1,1,0),(0,1,1),(1,1,0)$ respectively, all preserving $v-e+f$.
