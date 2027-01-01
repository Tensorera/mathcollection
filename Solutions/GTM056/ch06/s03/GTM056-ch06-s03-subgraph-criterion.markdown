# §3, Characterization and closedness of subgraphs

**Label:** §3, Characterization and closedness of subgraphs

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s03-basic-properties-of-graphs.tex#L8) · [Graph definition](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s02-definition-and-examples.tex#L5)

**Status:** Solved

Suppose $A$ is a subgraph with vertices $A\cap X^0$. An edge of $A$ is connected and disjoint from $X^0$, so it lies in one edge $e$ of $X$. Parametrize that edge of $A$ by $(0,1)$ with its two ends mapping into $X^0$. In an interval coordinate on $e$ this is a continuous injective function of an interval, hence strictly monotone. Neither end limit can lie in the interior of $e$, because continuity on the closed parametrizing interval and Hausdorffness would then identify a vertex with an interior point. Thus its image fills $e$, and the incident vertices belong to $A$. The argument also covers a loop, using its open-edge interval coordinate. Therefore $A$ is a union of whole closed edges and vertices.

Conversely let $A$ be such a union. Its trace on an ambient closed edge is either that whole edge or a subset of its finite endpoint set, hence closed. Thus $A$ is closed in $X$. It inherits Hausdorffness, a closed discrete vertex set and the required edge models. If a subset of $A$ has closed trace on each of its closed edges, its traces on omitted ambient edges are subsets of their finite endpoint sets and are closed as well. The ambient weak topology gives closedness in $X$ and hence in $A$. This proves the subgraph criterion.
