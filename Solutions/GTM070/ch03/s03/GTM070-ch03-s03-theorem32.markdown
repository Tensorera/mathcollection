# Theorem 3.2.

**Label:** Theorem 3.2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s03-homology-of-finite-graphs.tex#L80-L86)

Let the graph have $v$ vertices and $e$ edges. Its vertex space is discrete, so $H_0(X^0)=\mathbf Z^v$ and its higher homology vanishes. By Theorem 3.1 the relative homology is $\mathbf Z^e$ in degree one and zero otherwise. The pair sequence therefore gives $H_q(X)=0$ for $q>1$ and an exact sequence

```math
0\to H_1(X)\to\mathbf Z^e\xrightarrow{\partial_*}\mathbf Z^v\to H_0(X)\to0.
```

A subgroup of a finitely generated free abelian group is free, so $H_1(X)$ is free. If $r$ is the rank of the image of the middle map, rank additivity gives $\operatorname{rank}H_1(X)=e-r$ and $\operatorname{rank}H_0(X)=v-r$. Their difference in the stated order is $v-e=\chi(X)$. This argument includes isolated vertices and disconnected graphs.
