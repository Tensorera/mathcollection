# Chapter 15 · Proposition 15.13.

**Label:** Proposition 15.13.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L604-L606)

**Status:** Solved

Continuity of the inclusions gives necessity in all three assertions. Suppose the restriction of a pseudonorm $p$ to each stage is continuous. Then the topology induced by $p$ makes every inclusion continuous and is locally convex. The inductive limit topology therefore refines it, proving continuity of $p$.

For an absorbing absolutely convex set $A$, the gauge $p_A$ is a pseudonorm and $\{p_A<1\}\subset A\subset\{p_A\leq1\}$. The first inclusion makes $A$ a neighborhood whenever the gauge is continuous. Conversely if $A$ is a neighborhood, $(r/2)A\subset\{p_A<r\}$ proves continuity for every $r>0$. For $x\in M_\lambda$, membership of $x$ in $tA$ is equivalent to membership in $t(A\cap M_\lambda)$ for $t>0$. Thus $p_A|_{M_\lambda}=p_{A\cap M_\lambda}$, proving the second assertion by the first.

Finally, if $T|_{M_\lambda}$ is continuous for all $\lambda$, every continuous pseudonorm $q$ on $F$ gives a pseudonorm $q\circ T$ continuous on each stage. The first assertion makes it continuous on $E$. These pullbacks determine continuity of $T$ because $F$ is locally convex. Equivalently, inverse images of absorbing absolutely convex zero-neighborhoods are absorbing absolutely convex sets, since $T(tx)=tTx$, and their intersections with all stages are neighborhoods.
