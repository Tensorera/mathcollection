# GTM145 · Exercise II.2

- **Statement:** [back02-appendix-ii.tex](../../../ConvertedLatex%28EN%29/GTM145/chapters/back02-appendix-ii.tex)
- **Status:** Solved

**Theorem.** Let $M$ be a topological $n$-manifold (with a countable basis). $M$ is homeomorphic to a closed subset of some $\mathbb R^k$, and every closed subset of $\mathbb R^k$ which is homeomorphic to $M$ is a retract of a neighborhood.

**1. The imbedding.** $M$ is locally compact with a countable basis, so there are compact sets $K_1\subseteq K_2\subseteq\cdots$ with $K_i\subseteq\mathop{\mathrm{Int}}K_{i+1}$ and $\bigcup K_i=M$; $K_i=\emptyset$ for $i\leq0$. Let $L_i=K_i-\mathop{\mathrm{Int}}K_{i-1}$, compact, and $O_i=\mathop{\mathrm{Int}}K_{i+1}-K_{i-2}$, an open neighborhood of $L_i$ with compact closure. $O_i\cap O_j=\emptyset$ for $|i-j|\geq3$.

*A proper function.* By Tietze's theorem there is a continuous $\varrho_i:L_i\to[i-1,i]$ with the value $i-1$ on $L_i\cap K_{i-1}$ and $i$ on $L_i\cap L_{i+1}$ (these are disjoint closed sets: the first is in $\mathop{\mathrm{Int}}K_i$, the second in its complement). They fit together to a continuous $\varrho:M\to\mathbb R$ with $\varrho(L_i)\subseteq[i-1,i]$. $\varrho$ is proper, and $\varrho(O_i)\subseteq[i-2,i+1]$, as $O_i\subseteq L_{i-1}\cup L_i\cup L_{i+1}$.

*Local imbeddings.* $\bar O_i$ is a compact metrizable space of dimension at most $n$, a finite union of compact subsets of $n$-balls. By the theorem of Menger and Nöbeling there is an imbedding $g_i:\bar O_i\to\mathbb R^{2n+1}$. Let $\lambda_i:M\to[0,1]$ be continuous with $\lambda_i=1$ on $L_i$ and support in $O_i$. For $r=0,1,2$ let

```math
G_r(x)=\sum_{i\equiv r\,(3)}\lambda_i(x)\,(1,g_i(x))\in\mathbb R^{2n+2}.
```

For each $x$ at most one term is not $0$, and $G_r$ is continuous. Let $\Phi=(\varrho,G_0,G_1,G_2):M\to\mathbb R^k$, $k=1+3(2n+2)$.

*$\Phi$ is injective.* Let $\Phi(x)=\Phi(y)$, $x\in L_i$ and $r\equiv i$. $G_r(x)=(1,g_i(x))$, so $G_r(y)=(1,g_i(x))\neq0$, and $y\in O_j$ for some $j\equiv i\bmod3$. $\varrho(y)=\varrho(x)\in[i-1,i]$, and $\varrho(y)\in[j-2,j+1]$. For $j\geq i+3$ $j-2\geq i+1$, and for $j\leq i-3$ $j+1\leq i-2$. So $j=i$, $\lambda_i(y)=1$ and $g_i(y)=g_i(x)$, so $x=y$. $\Phi$ is proper, because $\varrho$ is. A proper continuous injective map into $\mathbb R^k$ is a homeomorphism onto a closed subset.

**2. The retraction.** Let $M\subseteq\mathbb R^k$ be closed. The open set $\mathbb R^k-M$ has a locally finite triangulation such that for every closed simplex $\alpha$

```math
\mathop{\mathrm{diam}}\alpha\leq\mathop{\mathrm{dist}}(\alpha,M).\tag{1}
```

(For example subdivide $\mathbb R^k$ into unit cubes, subdivide each closed cube with $\mathop{\mathrm{diam}}Q\gt \frac14\mathop{\mathrm{dist}}(Q,M)$ into $2^k$ cubes, and so on. Every point of $\mathbb R^k-M$ is after finitely many steps in cubes which are not subdivided any more. Triangulate the resulting locally finite division into cubes without new vertices outside the cubes' faces, by induction on the dimension of the faces, coning from the centers.)

Now define $N_0\subseteq N_1\subseteq\cdots\subseteq N_k=N$ and $r:N\to M$ exactly as in the text: $r=\mathrm{id}$ on $M$; for a vertex $v$ $r(v)$ is a point of $M$ with minimal distance from $v$ (it exists, as $M$ is closed); an $i$-simplex $\alpha$ with $\partial\alpha\subseteq N_{i-1}$ belongs to $N_i$ if $r|_ {\partial\alpha}$ extends to a map $\alpha\to M$, and then $r|_ \alpha$ is chosen such that $\mathop{\mathrm{diam}}r(\alpha)$ is at most twice the infimum of the diameters of all such extensions.

*$r$ is continuous on $N-M$*, because the triangulation is locally finite. *$N$ is a neighborhood of every $y\in M$, and $r$ is continuous at $y$:* let $\varepsilon\gt 0$ and $V_0=B(y,\varepsilon)$. Choose open sets $V_0\supseteq V_1\supseteq\cdots\supseteq V_{k+1}\ni y$ and $\delta_l\gt 0$ with

- $B(y,5\delta_l)\subseteq V_{l-1}$ and $V_l\subseteq B(y,\delta_l)$,
- $V_l\cap M$ is a proper $n$-ball in $M$,
- every simplex of the triangulation which meets $V_l$ has diameter at most $\delta_l$, and is contained in $V_{l-1}$, together with the points $r(v)$ of its vertices $v$.

The third condition replaces Lemma II.3. By (1) a simplex $\alpha$ which contains a point $x$ has $\mathop{\mathrm{diam}}\alpha\leq|x-y|$, and for its vertices $|v-y|\leq2|x-y|$ and $|r(v)-y|\leq|r(v)-v|+|v-y|\leq2|v-y|\leq4|x-y|$. So it is satisfied if $V_l$ is contained in a small enough ball around $y$. The second condition can be satisfied, since $M$ is a manifold with the relative topology.

Let $x\in V_{k+1}-M$ and let $\mathfrak S$ be a simplex which contains $x$. The vertices of $\mathfrak S$ are mapped into the ball $V_k\cap M$. If the $(i-1)$-skeleton of $\mathfrak S$ is in $N$ and mapped into $V_{k-i+1}\cap M$, $i\geq1$, then by Corollary II.5 for every $i$-face $\alpha$ $r|_ {\partial\alpha}$ extends to a map into $V_{k-i+1}\cap M$, whose diameter is at most $2\delta_{k-i+1}$. So $\alpha\subseteq N$, $\mathop{\mathrm{diam}}r(\alpha)\leq4\delta_{k-i+1}$, and as $r(\alpha)$ meets $V_{k-i+1}\subseteq B(y,\delta_{k-i+1})$, $r(\alpha)\subseteq B(y,5\delta_{k-i+1})\subseteq V_{k-i}$. After $k$ steps $\mathfrak S\subseteq N$ and $r(\mathfrak S)\subseteq V_0=B(y,\varepsilon)$. So $V_{k+1}\subseteq N$ and $r(V_{k+1})\subseteq B(y,\varepsilon)$. So $r$ is a continuous retraction of the neighborhood $N$ onto $M$. $\blacksquare$
