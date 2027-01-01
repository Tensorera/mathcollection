# Proposition 6.1

**Label:** Proposition 6.1

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s06-the-euler-characteristic-of-a-finite-graph.tex#L10)

**Status:** Solved

A tree with no edges is a single vertex, of Euler characteristic one. In a finite tree with an edge, take a longest simple path. An endpoint cannot have another incident edge, since that would either extend the path or create a circuit. Delete this leaf and its incident edge. The remaining graph is connected because no path between remaining vertices needs the leaf, and it is acyclic as a subgraph. Its Euler characteristic equals the original one, since both counts decrease by one. Induction proves the assertion.
