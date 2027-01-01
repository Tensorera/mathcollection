# Chapter 17 · Proposition 17.17.

**Label:** Proposition 17.17.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L955-L961)

**Status:** Solved

In a Banach space, tagged sums have a limit as mesh tends to zero exactly when any two sums of sufficiently small mesh are arbitrarily close. For sufficiency take a sequence of sums with meshes tending to zero. The criterion makes it Cauchy, and comparison with this sequence shows every sufficiently fine sum approaches its limit.

Suppose the full integral exists. Given two sufficiently fine tagged sums on $[c,d]$, complete both with identical fine tagged partitions on $[a,c]$ and $[d,b]$, omitting degenerate pieces. The difference between the completed sums is exactly the original difference. The full Cauchy criterion therefore gives the criterion on $[c,d]$, proving integrability. Taking fine partitions containing a chosen splitting point shows that the whole integral equals the sum of its two restricted integrals.

Conversely suppose the two piece integrals exist and $\alpha$ is continuous at $c$. Write $M=\sup\|\Phi\|$. Sums from partitions containing $c$ approach the sum of the two integrals by their definitions. For a partition crossing $c$ inside $[u,v]$, insert $c$ and choose arbitrary legal tags on the two new intervals. If the old tag was $\tau$, the norm of the change is bounded by $2M(|\alpha(c)-\alpha(u)|+|\alpha(v)-\alpha(c)|)$, by splitting the old increment into two. This tends uniformly to zero with the mesh by continuity at $c$. Thus all sufficiently fine tagged sums approach the same sum of integrals. Endpoint splits follow from the zero integral on a degenerate interval.
