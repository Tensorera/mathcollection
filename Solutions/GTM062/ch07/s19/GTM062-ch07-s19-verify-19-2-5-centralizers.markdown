# 19.2.5. Theorem. Centralizers of the cyclic factors.

**Label:** 19.2.5. Theorem. Centralizers of the cyclic factors.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s19-ss02-soluble-groups-satisfying-the-maximal-condition.tex#L53)

**Status:** Solved

For $0\le i<n$ let $Z_{i+1}$ be the kernel of the conjugation action on $G_{i+1}/G_i$. Equivalently $Z_{i+1}/G_i$ is the centralizer of that factor in $G/G_i$. These kernels are normal in $G$. Their intersection $Z$ acts trivially on every factor, so $[Z\cap G_{i+1},Z]\le Z\cap G_i$. The intersections therefore form a central series for $Z$ and prove its nilpotence.

The map $G\to\prod_{i=1}^nG/Z_i$ has kernel $Z$, so it induces an injection on $G/Z$. Each $G/Z_{i+1}$ is isomorphic to a subgroup of $\operatorname{Aut}(G_{i+1}/G_i)$, which is abelian because the factor is cyclic. Thus $G/Z$ embeds in an abelian group and is abelian. Hence $G'\le Z$, and subgroups of the nilpotent group $Z$ are nilpotent.

The reference to 16.3.1 in the source is to a theorem. The intersection argument above also supplies the central series without relying on that reference.
