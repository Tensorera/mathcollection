# Chapter 9 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L312-L318)

**Status:** Solved

Choose the maximal almost disjoint family $D_\gamma$ of R. Its supremum equals $[X]$, since local finiteness would supply a further positive finite-measure set in any positive remainder. For measurable $E$, if $T$ contains each $E\cap D_\gamma$ modulo null sets, then $T\cup E^c$ contains every $D_\gamma$ modulo null sets. Thus $\mu(E\setminus T)=0$. This proves that $[E]$ is the supremum of the classes of $E\cap D_\gamma$. In particular positive $E$ meets some component in positive measure.

Finite subsums of $\sum_\gamma\mu(E\cap D_\gamma)$ are bounded by $\mu(E)$ by almost disjointness. If the indexed sum is finite, only countably many terms are positive. Unite those countably many intersections to obtain $H$. The remainder $E\setminus H$ has zero intersection measure with every component, hence is null. Countable additivity after disjointization now gives equality. If the sum is infinite, equality already follows from the finite subsum bound.

Use disjoint tagged copies of the $D_\gamma$ and define $\Phi([E])=([E\cap D_\gamma])_\gamma$ on their direct sum. This preserves differences, countable joins and measures, and is injective by the formula just proved. Given arbitrary measurable $F_\gamma\subset D_\gamma$, let $F$ be their supremum modulo null sets. For each fixed $\gamma$, $F_\gamma\cup(X\setminus D_\gamma)$ is an upper bound for all $F_\eta$ by almost disjointness. Consequently $F\cap D_\gamma$ equals $F_\gamma$ modulo null sets. This proves surjectivity and hence the required measure ring isomorphism. A null space corresponds to the trivial measure ring.
