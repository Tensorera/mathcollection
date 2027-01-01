# §4.13 — Generic weak mixing and zero entropy

**Label:** §4.13 — Generic weak mixing and zero entropy

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s13-comments.tex#L10)

On a standard nonatomic probability space choose increasing finite generating partitions $\alpha_j$. Each fixed block entropy is continuous in the weak automorphism topology because finite powers are continuous there and atom masses of finite intersections vary continuously in symmetric-difference distance. Consequently the zero-entropy class is

$\bigcap_{j,r\ge1}\bigcup_{n\ge1}\{T:H(\bigvee_{i=0}^{n-1}T^{-i}\alpha_j)<n/r\}$,

by the subadditive rate formula and the increasing generator theorem (Theorem 4.22). This is $G_\delta$. Periodic maps are dense. Indeed for a finite test partition $D$ take the finite directed graph of masses $m(D_i\cap T^{-1}D_j)$. Inflow equals outflow at every vertex, so subtracting successive positive cycles with weight their smallest edge decomposes the flow into finitely many weighted cycles. Split each edge set accordingly using nonatomicity and cycle equal-mass pieces by measure isomorphisms whose composite is the identity. The resulting periodic map has the same pullbacks of $D_j$ as $T$. Periodic maps have zero rate, proving density.

Using the cited generic weak mixing and meagreness of strong mixing, the intersection of the two dense $G_\delta$ sets with the complement of the meagre set is residual by Baire's theorem. The source's $G_s,G_o$ denote $G_\delta$. The unrestricted phrase ‘on a given space’ needs qualification. On two equal atoms the automorphism group is discrete and no element is weak mixing.

Here are details independent of the two genericity citations. Work modulo zero. The weak topology is Polish in the standard nonatomic case. Indeed the measure algebra with symmetric-difference distance is complete separable, and its automorphisms embed by recording images and inverse images of a countable dense algebra in two countable products of this metric space. The image is closed. Coordinate limits preserve distances and Boolean operations, extend by continuity, and are mutual inverses since pointwise convergence of isometries passes to compositions by the triangle inequality. The Lebesgue space realization theorem gives point transformations modulo zero. Testing pullbacks alone suffices since near $T$ one controls images of $A$ by testing pullbacks of $TA$.

Mixing maps are dense. Discard null cells of $D$, write $p_i=m(D_i)$ and $q_{ij}=m(D_i\cap T^{-1}D_j)$. Replace $q$ by $q'=(1-\delta)q+\delta pp^{\mathsf t}$ for $0<\delta<1$. The stationary two-sided Markov shift with transition probabilities $q'_{ij}/p_i$ and law $p$ is mixing by Theorem 1.27 and nonatomic when there are at least two cells (refine first if necessary, so the largest transition probability is strictly below one). Within each $D_i$ trim surplus edge sets and redistribute the trimmings to deficits to obtain masses $q'_{ij}$. The total mass relabeled is at most $\delta$. Identify these pieces by measure isomorphisms with the time $(0,1)$ cylinders $(i,j)$. Transporting the shift back gives pullbacks of each test cell within $\delta$ of the desired ones, and likewise for unions.

For $A,B$ in the countable dense algebra put
$$c_n(T)=m(T^{-n}A\cap B)-m(A)m(B).$$
Require for every such pair and all integers $r,L>0$ that some $N\ge L$ satisfy $N^{-1}\sum_{n=0}^{N-1}|c_n(T)|^2<1/r$. These are open conditions for fixed pair and $r,L$. The averages converge by the mean ergodic theorem on the square applied to tensor squares of the centered indicators. Hence the requirements give limit zero, equivalently weak mixing by boundedness, Cauchy–Schwarz and uniform approximation of correlations by the dense tests. This proves the dense $G_\delta$ assertion. Finally fix $m(A)=1/2$, $B=A$. Each closed set requiring $|c_n|\le1/8$ for all $n\ge N$ misses every periodic transformation and so has empty interior. Their countable union contains all strongly mixing maps.

Even the zero-entropy $G_\delta$ assertion separately fails in full generality. On an uncountable product of fair bits, any countable family of weak neighborhoods of the identity admits basic subneighborhoods testing altogether only countably many coordinates, since each measurable test set depends modulo zero on countably many coordinates by generation of the product sigma algebra. Shift a disjoint doubly infinite sequence of coordinates and fix the rest. This lies in every neighborhood and has entropy at least $\log 2$ by independence, contradicting any proposed representation of the zero-entropy class.
