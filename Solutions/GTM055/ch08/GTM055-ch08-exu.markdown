# Chapter 8 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L242-L250) · [Proposition 8.7.](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L613-L622)

**Status:** Solved

(i) On each partition piece $D$, $|\mu(D)|\le\mu_+(D)+\mu_-(D)$. Summation gives the upper bound and intersecting $E$ with the two Hahn sets attains it, also for infinite variation. Thus $|\mu|=\mu_++\mu_-$. Integrability for both parts is equivalent to $\int|f|\,d|\mu|<\infty$. The triangle inequality gives $|\int f\,d\mu|\le\int|f|\,d|\mu|$, correcting the malformed differential in the source. Use a measurable version of the limit, for example zero where the sequence fails to converge. Dominated convergence for $|\mu|$ with bound $2|\varphi|$ gives $\int|f_n-f|\,d|\mu|\to0$. This bounds both $|\int |f_n-f|\,d\mu|$ and $|\int f_n\,d\mu-\int f\,d\mu|$.

(ii) Write $\zeta=\mu+i\nu$. On every piece the modulus dominates each component modulus and is bounded by their sum. Taking partition suprema gives $\max(|\mu|(E),|\nu|(E))\le |\zeta|(E)\le |\mu|(E)+|\nu|(E)$. The upper bound is finite by (i) and the finite-valued Hahn components. For disjoint $E,F$, joining partitions gives $|\zeta|(E\cup F)\ge |\zeta|(E)+|\zeta|(F)$ by approximation to the suprema. Splitting any partition along $E,F$ and applying the triangle inequality gives the reverse bound. For a disjoint sequence the remainder after finitely many pieces has variation at most its measure under the finite measure $|\mu|+|\nu|$, tending to zero by continuity from above. Finite additivity therefore yields countable additivity. This proves Proposition 8.7.

Dominated convergence for $|\zeta|$ gives $\int|f_n-f|\,d|\zeta|\to0$ as in (i). The complex integral estimate $|\int h\,d\zeta|\le\int|h|\,d|\zeta|$ follows for simple functions by disjoint summation and then by simple approximation in $L^1(|\zeta|)$, which also controls both component integrals. Apply it to $h=|f_n-f|$ and $h=f_n-f$ for both conclusions. On an incomplete space an arbitrary modification of the limit on a null set may fail measurability, so the measurable-version convention is necessary unless measurability is assumed.
