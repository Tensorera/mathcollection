# 4.3.4

**Label:** 4.3.4 — basic subgroups of primary components

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s04-basic-subgroups.tex#L4-L10)

Let $G=\bigoplus_pG_p$ be a torsion abelian group and take a basic subgroup $B_p\le G_p$ for each prime. Put $B=\bigoplus_pB_p$. As each $B_p$ is a direct sum of cyclic groups, their combined decomposition expresses $B$ as a direct sum of cyclic groups. For every integer $n\ge0$, coordinatewise multiplication gives

```math
nG\cap B=\bigoplus_p(nG_p\cap B_p)=\bigoplus_p nB_p=nB,
```

using purity in the components. Thus $B$ is pure. The coordinate quotient maps induce $G/B\cong\bigoplus_p(G_p/B_p)$. Each term is divisible, and a finite-support tuple has an $n$th root supported in the same finite set by choosing roots there and zero elsewhere. Thus the quotient is divisible, proving all three conditions for $B$ to be basic.
