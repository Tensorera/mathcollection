# GTM154 · Chapter 5 · T.

- **Statement:** [ch05-ex01-problems.tex · T.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch05-ex01-problems.tex)
- **Status:** Solved

(i) Intersect all towers containing $x$, including $X$. Both closure conditions survive intersection, giving a unique smallest tower. The upper cone of $x$ is a tower, so $x$ is least in $t_x$. Minimality gives $y\in t_x\iff t_y\subseteq t_x$. Hence $\{x\}\cup t_{\phi(x)}$ lies inside $t_x$ and is itself a tower since $x$ lies below the second piece and its image belongs there. This gives equality.

(ii) Write $A_y$ for the stated strict segment. The union $A_y\cup t_y$ lies in $t_x$ and contains $x$, so being a tower is equivalent to equality by minimality. For normal $y$ all points are thus comparable with $y$ and every larger point belongs to $t_{\phi(y)}$ by (i), hence dominates $\phi(y)$.

(iii) The least point is hypernormal by definition. For hypernormal $y$ with $\phi(y)>y$, (i) and normality give
$t_x=A_y\cup\{y\}\cup t_{\phi(y)}$.
The first two pieces are precisely the strict predecessors of $\phi(y)$, all normal. Thus $\phi(y)$ is normal and hypernormal. Equality needs no argument.

For a nonempty chain of hypernormal points with supremum $u$, tower closure gives $u\in t_x$. Each $z<u$ in $t_x$ lies below some chain member $y$, since otherwise comparability with every member makes $z$ an upper bound. Thus $z$ is normal and $\phi(z)\le y\le u$ by (ii). Consequently $A_u\cup t_u$ is closed under $\phi$. A nonempty chain confined to $A_u$ has supremum in $t_x$ at most $u$, hence in this union. Otherwise the portion in $t_u$ is cofinal and supplies the supremum there. By (ii) $u$ is normal, hence hypernormal. The hypernormal points therefore form a tower over $x$ and exhaust $t_x$.

(iv) All points are now comparable. A fixed point $y$ has singleton tower so is maximal by normality. Otherwise $\phi(y)$ is its successor by (ii). Nonempty subsets have suprema by chain closure, and the empty subset has supremum $x$ internally. Apply L.

(v) The nonempty chain $t_x$ contains its own supremum. Its image lies in the tower and is at least that large, forcing equality.
