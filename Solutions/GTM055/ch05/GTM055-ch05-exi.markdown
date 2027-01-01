# Chapter 5 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L158-L168)

**Status:** Solved

Regard endpoints as vertices of a finite directed graph and segments as edges. If any edge remains, start along one and continue following unused outgoing edges until a vertex is repeated. Before a repetition a newly reached vertex has an incoming edge and has used no outgoing edge, so balance assures that continuation is possible. Finiteness forces a repetition. The portion between the first occurrence of the repeated vertex and its return is a directed cycle with no repeated intermediate vertex.

Remove that cycle. At every one of its vertices precisely one incoming and one outgoing edge have been removed, so balance remains. Iteration terminates because each cycle removes at least one edge. Concatenate the segments of each directed cycle in their order. This partitions all edges into closed polygonal arcs and preserves their formal sum. The geometric intersection assumption ensures that different arcs can meet only at common vertices and that a cycle with distinct intermediate vertices has no crossing.

Under (ii') the first cycle through any vertex exhausts both incident directed edges there. No other cycle can use that vertex. Thus the cycles are simple and pairwise disjoint, using the customary convention that the given line segments are nondegenerate. The empty collection gives the empty formal sum.
