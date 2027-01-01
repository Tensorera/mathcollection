# Chapter 8 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L174)

**Status:** Solved

Given $R\subset\bigcup_i R_i$ in the ring, disjointize $R\cap R_i$ by deleting the earlier pieces. Countable additivity on their union $R$ and monotonicity give $\lambda(R)\le\sum_i\lambda(R_i)$. Thus D gives equality on the ring. Splitting each covering member into its intersection with $R$ and difference from $R$ preserves total cost by finite additivity. Taking infima proves the Carathéodory condition for $R$.

Every set in the generated sigma-ring is covered by countably many ring sets, since such covered sets form a sigma-ring. For the given $E$ work on the union $Y$ of such a cover, using the trace ring there, or simply choose $Y$ to be that union of ring members and use all ring members contained in $Y$. This is admissible on $Y$ and generates the trace, since intersection with $Y$ is a countable union of intersections with its covering members. By A its generated measure agrees with $\mu$ on the trace. Choose a ring cover $R_i$ of $E$ costing less than $\mu(E)+\varepsilon/2$. Its union has excess measure below $\varepsilon/2$, and a finite initial union $R$ misses measure below $\varepsilon/2$ by continuity from below on $E$. Hence $\mu(E\triangle R)<\varepsilon$.

For $[a,b]$ use the ring of finite unions of relative intervals $(s,t]\cap[a,b]$, allowing $s<a$, or include $\{a\}$ separately. If the printed half-open intervals are required to have both endpoints in $[a,b]$, the example fails when $a$ is an atom. Take $a<b$, $f(a)=0$, $f(t)=1$ for $t>a$, and $E=\{a\}$. Every such union misses mass one. Allowing relative intervals as above fixes the claim.
