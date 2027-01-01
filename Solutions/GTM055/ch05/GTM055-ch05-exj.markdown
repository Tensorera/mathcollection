# Chapter 5 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L173-L177) · [Example G](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L651-L655)

**Status:** Solved

Use each distinct square once and orient its boundary counterclockwise. Its winding number is one in its interior and zero in its exterior by the square calculation in Example G. Thus the sum of these windings is one at each point off the grid lying in $L$, and zero outside $L$.

Subdivide the boundaries into edges. An edge shared by two selected squares occurs twice with opposite directions. Delete both occurrences. This leaves the integrals of the remaining edges unchanged from the original sum at every point where the original winding integrals are defined, since reversing a segment negates its integral. Every remaining edge has a selected square on one side and an unselected square on the other. Its relative interior belongs to the boundary. Conversely a nonvertex point of the boundary lies on such an edge. At a grid vertex on the boundary, the four incident squares include both selected and unselected ones, so some consecutive pair differs in selection and yields an incident remaining edge. Hence the union of the remaining edges is exactly $\partial L$.

The original collection was balanced, and deleting an opposite pair preserves balance at both endpoints. [Problem I](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L158-L168) now decomposes the remaining directed edges into closed polygonal arcs with the required boundary range. Their total winding is one on $L^\circ$ off the grid and zero outside $L$. Since winding is locally constant off the resulting range and points off the grid are dense in every open disk, the same values hold throughout $L^\circ$ and $\mathbb C\setminus L$ respectively.
