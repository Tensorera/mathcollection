# 6.

**Label:** 6.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex07-exercises.tex#L45)

If $G$ is nilpotent and $M$ is maximal proper, Lemma 7.4 gives $M\subsetneq N_G(M)$. Maximality forces $N_G(M)=G$, proving normality.

Conversely suppose every maximal proper subgroup is normal. Let $P$ be a Sylow $p$-subgroup. We first prove the assertion in the hint. If $N_G(P)\le H\le G$ and $x\in N_G(H)$, then $P$ and $xPx^{-1}$ are both Sylow $p$-subgroups of $H$. By conjugacy in $H$, choose $h\in H$ such that $xPx^{-1}=hPh^{-1}$. Then $h^{-1}x\in N_G(P)\le H$, so $x\in H$. This proves $N_G(H)=H$.

If $N_G(P)$ were proper, finiteness would place it inside a maximal proper subgroup $M$. The preceding argument gives $N_G(M)=M$, contradicting the hypothesis that $M$ is normal. Thus every Sylow subgroup is normal. By Exercise 5.8 their direct product is $G$, which is nilpotent by Proposition 7.5.

Finally a maximal proper subgroup $M$ of such a group is normal, and $G/M$ has no proper nontrivial subgroup by correspondence. Any nonidentity element must generate it, so it is cyclic, and its finite order must be prime since a cyclic group of composite order has a proper nontrivial subgroup. Hence $[G:M]$ is prime.
