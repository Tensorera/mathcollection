# 20.1.4. Theorem (Carter). Existence.

**Label:** 20.1.4. Theorem (Carter). Existence.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L66)

**Status:** Solved

Induct on $|G|$, the trivial group being its own Carter subgroup. Choose a minimal nontrivial normal subgroup $A$, elementary abelian of order $p^m$. By induction choose a Carter subgroup $L/A$ of $G/A$ and let $Q$ be a Hall $p'$-subgroup of $L$ by Hall's theorem. Put $K=N_L(Q)$.

The image $QA/A$ is the Hall $p'$-subgroup of the nilpotent group $L/A$, so it is normal there, and $QA\trianglelefteq L$. All $L$-conjugates of $Q$ are Hall $p'$-subgroups of $QA$ and therefore conjugate in $QA$. The generalized Frattini lemma gives $L=QA N_L(Q)=AK$.

Let $P$ be the inverse image in $L$ of the Sylow $p$-subgroup of $L/A$. Then $P$ is a normal Sylow $p$-subgroup of $L$. The subgroup $Q$ is nilpotent since it embeds in $L/A$. Now $K=Q(K\cap P)$, as $L=QP$ and $Q\le K$. Both factors are normal in $K$ and have coprime orders, so they commute and have trivial intersection. Their direct product is nilpotent.

If $g\in N_G(K)$, normality of $A$ gives $L^g=(AK)^g=AK=L$. Its image in $G/A$ thus normalizes the Carter subgroup $L/A$, whence $g\in L$. Exercise 20.1.3 applied in $L$ gives $N_L(K)=K$, since $K=N_L(Q)$ and $Q$ is Hall in $L$. Therefore $N_G(K)=K$. This constructs a Carter subgroup.
