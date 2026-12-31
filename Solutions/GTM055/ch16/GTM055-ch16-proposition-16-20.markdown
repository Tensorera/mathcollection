# Chapter 16 · Proposition 16.20.

**Label:** Proposition 16.20.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L703-L711)

**Status:** Solved

A family $A\subset F$ is equicontinuous exactly when $A\subset V^0$ for some zero neighborhood $V$, by rescaling the unit disk. Since $V$ absorbs each $x$, this gives $p_A(x)=\sup_{y\in A}|\langle x,y\rangle|<\infty$. This seminorm is continuous since it is bounded by one on $V$. Finite unions and scalar multiples preserve equicontinuity, and every singleton is equicontinuous. Thus the collection is admissible and its topology is contained in $\mathcal T$.

For any zero neighborhood $U$ choose a closed absolutely convex zero neighborhood $C\subset U$. Separation by continuous functionals gives $C={}^0(C^0)$. For any prescribed base choose $V$ in it with $V\subset C$. Then $\{p_{V^0}<1\}\subset{}^0(V^0)\subset C\subset U$. This proves the reverse inclusion even using only the polars of that base. If admissibility of the generating family itself is desired, include all positive dilates of these polars. A common smaller base neighborhood and a sufficiently large dilate dominate any two members, balance handles complex scalars, and continuity puts each $y\in F$ in some base polar.
