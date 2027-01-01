# Chapter 14 · Proposition 14.7.

**Label:** Proposition 14.7.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L585-L611)

**Status:** Solved

Pseudonorm balls are convex by subadditivity and homogeneity. Their finite intersections and translates form a convex base, which in particular supplies a convex neighborhood base at zero.

Given a convex zero-neighborhood $C$, choose a balanced zero-neighborhood $V\subset C$. Then $W=\bigcap_{|u|=1}uC$ contains $V$, is convex and lies in $C$. It is invariant under unimodular multiplication by reindexing the intersection. Convexity with zero gives invariance under contractions by real numbers in $[0,1]$, so it is balanced. This constructs an absolutely convex base.

Conversely let $W$ run through an absolutely convex zero-neighborhood base. Each $W$ is absorbing by continuity of $\lambda\mapsto\lambda x$ at zero. Its Minkowski function $p_W$ is a pseudonorm and $\{p_W<1\}\subset W\subset\{p_W\leq1\}$. For every $r>0$, $(r/2)W\subset\{p_W<r\}$, so $p_W$ is continuous at zero and hence everywhere by the reverse triangle inequality. The original topology therefore makes all the gauges continuous, and every original zero-neighborhood contains a gauge ball by the first inclusion. These two containments identify the topologies.
