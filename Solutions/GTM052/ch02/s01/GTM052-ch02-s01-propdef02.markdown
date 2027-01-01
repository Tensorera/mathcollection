# Proposition-Definition 1.2.

**Label:** Proposition-Definition 1.2.

[Source and embedded verification](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s01-sheaves.tex#L86-L94)

**Status:** Solved

For each open $U$ take functions $s$ with $s(P)\in\mathcal F_P$ that locally are germ functions of sections of $\mathcal F$. Pointwise addition and negation preserve this property, since two representatives can be restricted to a common neighborhood. The empty open has just the empty function, giving the zero group. Ordinary function restriction is compatible with these operations and satisfies the restriction identities.

If two such functions agree on a cover, they agree at every point. Compatible functions on a cover glue uniquely as functions, and the resulting function is locally represented because this is already true within each cover member. Thus $\mathcal F^+$ is a sheaf. The map $\theta_U(t)(P)=t_P$ is additive and commutes with restriction, defining the canonical morphism.

Given a sheaf $\mathcal G$ and a morphism $\varphi:\mathcal F\to\mathcal G$, take $s\in\mathcal F^+(U)$ and choose local representatives $t_i\in\mathcal F(U_i)$ on a cover. At each point of $U_i\cap U_j$ their germs agree, so they become equal on a neighborhood of that point. Applying $\varphi$ and using separatedness of $\mathcal G$ shows that $\varphi(t_i)$ and $\varphi(t_j)$ agree on the entire overlap. Glue them in $\mathcal G(U)$ to define $\psi_U(s)$. Refining by intersections of two representing covers proves independence of choices. A common refinement also proves additivity, and restricting the cover proves naturality. The one-member cover gives $\psi\theta=\varphi$. Every factorization must have the same restrictions on all $U_i$, hence equals $\psi$ by separatedness.

Any two objects with this universal property admit unique comparison maps preserving the canonical morphisms. Their composites are the identities by uniqueness. Finally the stalk map $\theta_P$ is surjective because each germ of a locally represented function has a representative near $P$ from $\mathcal F$. It is injective because a germ function vanishing on a neighborhood has zero value at $P$, which is precisely the original germ there. Thus $\mathcal F_P\cong\mathcal F_P^+$. If $\mathcal F$ was already a sheaf, the identity factorization and uniqueness give an inverse to $\theta$.
