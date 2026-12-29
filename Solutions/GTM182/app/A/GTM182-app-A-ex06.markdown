# GTM182 · A.VI

- **Statement:** [ch12-s02-a-topology.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch12-s02-a-topology.tex)
- **Status:** Solved

**Convex implies starlike.** Let $G$ be convex and $a\in G$ any point. For $z\in G$ the segment $\overline{az}$ lies in $G$. So $G$ is starlike with respect to each of its points.

**Starlike implies simply connected.** Let $G$ be starlike with respect to $a$, and let $C\subset G$ be a closed Jordan curve. We show $\mathop{\mathrm{Int}}(C)\subset G$. Let $z\in\mathop{\mathrm{Int}}(C)$. If $z=a$, then $z\in G$. Otherwise consider the ray that starts at $z$ and points away from $a$, $\lbrace z+t(z-a):t\ge0\rbrace$. It is connected and unbounded and starts in the bounded set $\mathop{\mathrm{Int}}(C)$. So it meets the boundary $C$ of $\mathop{\mathrm{Int}}(C)$ in a point $z_1=z+t(z-a)$, $t\gt 0$. Now $z_1\in C\subset G$, so $\overline{az_1}\subset G$. The point $z=a+\frac1{1+t}(z_1-a)$ lies on this segment, so $z\in G$. Hence the interior of every closed Jordan curve in $G$ belongs to $G$, i.e. $G$ is simply connected. (With the definition by homotopy: $(z,s)\mapsto a+(1-s)(z-a)$ contracts every closed path in $G$ to the point $a$.)

**A starlike domain that is not convex.** $G=\mathbb R^2\setminus\lbrace (x,0):x\le0\rbrace$ is starlike with respect to $a=(1,0)$: a segment from $a$ to a point $z\in G$ meets the $x$-axis only at $a$, unless $z$ is on the positive $x$-axis, in which case the segment lies in the positive $x$-axis. $G$ is not convex: the segment between $(-1,1)$ and $(-1,-1)$ contains $(-1,0)\notin G$. $\square$
