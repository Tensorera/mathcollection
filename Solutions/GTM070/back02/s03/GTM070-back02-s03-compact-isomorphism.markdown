# §3, Extension (b). De Rham's theorem with compact supports

**Label:** §3, Extension (b). De Rham's theorem with compact supports

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/back02-s03-statement-and-proof-of-de-rham-s-theorem.tex#L256)

For $E=D^*$ or $E=C_S^*(-;\mathbb R)$ put $E_\infty(M)=\varinjlim_K E(M-K)$ over compact subsets ordered by inclusion, with restriction maps. There is a short exact sequence $0\to E_c(M)\to E(M)\to E_\infty(M)\to0$. Indeed a section represents zero at infinity exactly when it vanishes outside some compact set. For smooth singular cochains a representative on $M-K$ extends degreewise by zero on the other cube generators. For a form $\omega$ on $M-K$ choose a compactly supported smooth function $\chi$ equal to one on a neighborhood of $K$, using finitely many coordinate bump functions. Extend $(1-\chi)\omega$ by zero across $K$. This is smooth and agrees with $\omega$ outside the larger compact set $K\cup\operatorname{supp}\chi$, proving surjectivity to the colimit.

Integration defines a map between these short exact sequences. It is a cohomology isomorphism on $M$ by Theorem 3.1 and on the complexes at infinity by exactness of filtered colimits and Theorem 3.1 on every $M-K$. Those open manifolds are paracompact because each lies componentwise in the second-countable components of $M$. The long exact sequences and five-lemma give the comparison on compactly supported complexes. Finally ordinary and smooth relative cohomology of $(M,M-K)$ agree by Corollary 2.2 and the pair sequences. Taking their filtered colimit identifies the smooth target with ordinary $H_c^q(M;\mathbb R)$. Thus integration induces $H^q(D_c^*(M))\cong H_c^q(M;\mathbb R)$.

Source defect: the nested expression $H^q(D_c^*(D_c^*(M)))$ should read $H^q(D_c^*(M))$.
