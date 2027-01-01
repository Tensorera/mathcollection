# Theorem 4.2, union of a chain of trees

**Label:** Theorem 4.2, union of a chain of trees

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s04-trees.tex#L62)

**Status:** Solved

Let $\{T_\lambda\}$ be a nonempty family of trees linearly ordered by inclusion and put $T=\bigcup_\lambda T_\lambda$. It is a subgraph by the union property of subgraphs. Any two of its vertices belong to two members of the chain, and the larger of those members contains both. An edge path in that member joins them. Hence $T$ is connected.

If $T$ contained a nonempty reduced closed edge path, it would use only finitely many edges. For each of these choose a chain member containing it. The largest among this finite list contains the entire closed reduced path, contradicting that it is a tree. Thus $T$ is a tree. In the application of Zorn's lemma to trees containing a fixed tree, this union is an upper bound for every nonempty chain, while the fixed tree bounds the empty chain.
