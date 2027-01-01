# Chapter 14 · Proposition 14.14.

**Label:** Proposition 14.14.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L735-L737)

**Status:** Solved

Regard $E$ as a real vector space. An interior point of a convex set is internal because for each direction $v$ the map $t\mapsto x+tv$ is continuous at zero. Example G therefore supplies a nonzero real-linear functional $f$ with $f(u)\leq f(v)$ for $u\in C$ and $v\in D$.

Suppose first that $C$ has interior. Choose $u_0$ and a symmetric zero-neighborhood $V$ such that $u_0+V\subset C$, and fix $v_0\in D$. Applying the inequality to $u_0\pm h$ gives $|f(h)|\leq f(v_0)-f(u_0)$ for $h\in V$. A linear functional bounded on a zero-neighborhood is continuous by scaling that neighborhood. If $D$ has interior, apply the same argument to $-f$ with the sets interchanged.

The numbers $\sup_C f$ and $\inf_D f$ are finite because both sets are nonempty and each bounds the other in the indicated order. Choose $c$ between them. Then $\{x:f(x)=c\}$ is a separating hyperplane.
