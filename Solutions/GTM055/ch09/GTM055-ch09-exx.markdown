# Chapter 9 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L365)

**Status:** Solved

Enumerate the positive-measure cells as $E_1,\ldots,E_N$, and put $t_0=0$ and $t_i=\sum_{j\le i}\mu(E_j)$. These nodes are strictly increasing and end at $\mu(X)$. Write $I_i=[t_{i-1},t_i)$, optionally including the last endpoint in $I_N$ since it is null. The printed partition symbol rendered as $2$ is understood as the partition with these nodes, including $t_0$.

Every ring class has a unique expression $[\bigcup_{i\in J}E_i]$ after null cells are discarded, since a differing positive cell would give a positive symmetric difference. Map this class to $[\bigcup_{i\in J}I_i]$. The image consists exactly of the classes from the interval ring. Lengths give equality of measures, and union, intersection and difference act on the index sets, proving preservation of all three operations.

For a refinement enumerate the positive children of $E_1$ first, followed by those of $E_2$, and so on. A null parent has no positive child. The child lengths sum to each parent length, so their cumulative endpoints include all the old nodes. Each old interval is the union of its child intervals modulo endpoints. The new map thus extends the old map and its partition refines the old partition.
