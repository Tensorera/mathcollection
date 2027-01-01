# V§5 Theorem 5.22, verification of claims (a)–(e)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s05-semantic-embeddings-and-undecidability.tex#L594-L665)

**Label:** V§5 Theorem 5.22, verification of claims (a)–(e)

**Status:** Solved

Write $U=G\times\omega$ for the ambient set. The atoms of $B$ are singletons, and the atoms of $B_0$ are the blocks $D_{e,j}$. Both algebras are atomic. A set in $B$ is either finite or differs finitely from a nonempty union of cylinders. A finite set meets only finitely many blocks, so its least $B_0$-cover is their union. A set almost containing a cylinder meets all but finitely many blocks, because every block meets every cylinder. Its least $B_0$-cover is again the union of the blocks it meets, now a cofinite union. This verifies membership in $BP^2$.

**(a)** If $Z$ is almost equal to the union of the cylinders indexed by $S$, then outside finitely many blocks its intersection with a block has size $\sum_{g\in S}|D_{e,j}\cap C_g|$. This is zero when $S$ is empty and at least four when $|S|\ge2$. The condition $\Delta(Z)$ requires size two or three in every block, so $S$ is a singleton.

**(b)** Every $C_g$ meets every block in two or three points by construction. Thus $\Delta(C_g)$ holds.

**(c)** Suppose $X,Y$ in the domain are both almost equal to $C_g$. For any $Z\in B$, its intersection with $C_g$ is finite or cofinite in $C_g$. Outside finitely many blocks, $X$ and $Y$ agree there with $C_g$ and $Z$ either includes all of the cylinder's block intersection or misses it entirely. Choosing any such block witnesses the displayed $\operatorname{Eq}$ formula. Conversely, if $X,Y$ represent different cylinders, $X\cap Y$ is finite. In every block where this intersection has two or three points, select one point and collect all selected points into a finite set $Z\in B$. This $Z$ splits every candidate intersection into two nonempty pieces, so no block witnesses the condition for this $Z$. Thus $\operatorname{Eq}$ is precisely almost equality on the domain.

**(d) Source correction.** In the adjacency formula one must use inequality of equivalence classes and quantify over representatives in the domain. Explicitly use $\neg\operatorname{Eq}(X,Y)$ together with

$$\forall u\forall v\bigl((\Delta(u)\wedge\Delta(v)\wedge\operatorname{Eq}(u,X)\wedge\operatorname{Eq}(v,Y))\to\exists z\,[\operatorname{At}_{B_0}(z)\wedge N_2(u\wedge z)\wedge N_2(v\wedge z)]\bigr),$$

where $N_2$ says exactly two $B$-atoms lie below its argument. All these notions are first-order in the Boolean pair, since Boolean operations are definable from the order. For adjacent distinct $g,h$ the infinitely many blocks $D_{\{g,h\},j}$ meet both cylinders in two points. Any allowed representatives differ from those cylinders at only finitely many points, so some such block remains unaffected. Conversely if the formula holds, use the exact representatives $C_g,C_h$. A witnessing block has both $g$ and $h$ as endpoints of its edge. They are distinct, so they are adjacent.

The printed unrestricted universal quantification fails even for an edge: the whole universe satisfies the printed $\operatorname{Eq}(U,C_g)$ for each $g$, but its intersection with a block containing at least two vertices' contributions has at least four points. Literal inequality of representatives also need not express distinct quotient vertices.

**(e)** By (a)–(c) every domain element represents exactly one cylinder class, and all cylinders occur. The map $g\mapsto[C_g]$ is therefore bijective. The corrected (d) proves that it preserves and reflects adjacency, so it is the required graph isomorphism. This establishes the semantic embedding with the indicated repairs.
