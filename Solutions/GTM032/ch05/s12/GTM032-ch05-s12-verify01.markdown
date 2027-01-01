# Chapter V, §12 — Union of a chain of ideals

**Label:** Chapter V, §12, verification that the union of a chain of ideals is an ideal

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex08-exercises.tex#L150)

**Status:** Solved

For a nonempty chain $V$, its union $C$ contains zero. Given $x,y\in C$, one member of the chain contains both, so it contains $x-y$. For $r$ in the ambient ring, a member containing $x$ contains $rx$. Thus $C$ is an ideal, disjoint from $S$ because every member is. The empty chain has upper bound $A$.

The lemma and the definition of $U$ reverse the intended inclusion. One must require $B\supseteq A$, hence $C\supseteq A$ and $P\supseteq A$. With this correction, a maximal disjoint ideal $P$ exists by Zorn. For $a,b\notin P$, select $p+ra,q+sb\in S$ with $p,q\in P$ by maximality. If $ab\in P$, their product belongs to $P\cap S$, impossible. Thus $P$ is prime. The printed inclusion fails, for example, for $A=(6)$ in $\mathbb Z$ and $S=\{1,6,6^2,\ldots\}$ would violate disjointness, so instead take $S=\{1\}$ in $\mathbb Z/6\mathbb Z$ and $A=0$. No prime ideal is contained in zero there.
