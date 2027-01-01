# Proposition 28.26. — Saturation of a definable substructure

**Label:** Proposition 28.26.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L372)

**Status:** Solved

Let $B=P^A$. Closure under operations, including constants, ensures that terms on members of $B$ have the same values in $B$ and $A$. For each formula $\varphi$ with parameters from $B$, relativize existential quantifiers to $P$ using conjunction and universal quantifiers using implication. Formula induction then gives $B\models\varphi[\bar b]$ iff $A\models\varphi^P[\bar b]$ for tuples from $B$. The atomic step uses the restricted relations, and the guards restrict witnesses and universal tests exactly to $B$.

For a finitely satisfiable unary set $p$ over $X\subseteq B$ with $|X|<\mathfrak m$, the set $\{P(v_0)\}\cup\{\varphi^P:\varphi\in p\}$ is finitely satisfiable in $A$. Its realization by saturation belongs to $P^A$ and realizes $p$ in $B$. Thus $B$ is $\mathfrak m$-saturated and, since it is infinite, 28.3 gives $|B|\ge\mathfrak m$.
